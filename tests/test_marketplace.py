"""Portable acceptance checks. No external dependencies or network calls."""

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path: str) -> dict:
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class MarketplaceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)
        self.catalog = read("catalog.json")["plugins"]

    def invoke(self, *args, ok=True):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(ROOT / "install.py"), *args],
            cwd=self.work, text=True, capture_output=True, encoding="utf-8",
        )
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout

    def test_catalog_is_current(self):
        subprocess.run([sys.executable, str(ROOT / "tools/catalog.py"), "--check"], cwd=self.work, check=True)

    def test_manifests_resolve_to_same_skills(self):
        codex = read(".agents/plugins/marketplace.json")
        claude = read(".claude-plugin/marketplace.json")
        self.assertEqual(codex["name"], claude["name"])
        for market in (claude, codex):
            self.assertEqual([x["name"] for x in market["plugins"]], [p["name"] for p in self.catalog])
        containers = read("skills.sh.json")["paths"]
        self.assertEqual(len(containers), len(self.catalog))
        for plugin, cx, cc, container in zip(self.catalog, codex["plugins"], claude["plugins"], containers):
            self.assertEqual(cc["source"], cx["source"]["path"])
            self.assertEqual(cc["source"], "./" + plugin["path"])
            self.assertEqual(container, cc["source"] + "/skills")
            for client in ("claude", "codex"):
                manifest = read(f"{plugin['path']}/.{client}-plugin/plugin.json")
                self.assertEqual(manifest["name"], plugin["name"])
                self.assertEqual(manifest["version"], plugin["version"])
                self.assertTrue((ROOT / plugin["path"] / manifest.get("skills", "./skills/")).is_dir())

    def test_local_links(self):
        docs = {ROOT / "README.md", *ROOT.glob("plugins/*/skills/*/SKILL.md")}
        docs.update(ROOT.glob("plugins/design/**/*.md"))
        for md in sorted(docs):
            for link in re.findall(r"\]\(([^ )]+)\)", md.read_text(encoding="utf-8")):
                if not link.startswith(("http:", "https:", "#")):
                    self.assertTrue((md.parent / link.split("#")[0]).exists(), (md, link))

    def test_examples_are_linked_and_portable(self):
        for plugin in self.catalog:
            if plugin["name"] not in {"python", "data-ai", "engineering", "design"}:
                continue
            for skill in plugin["skills"]:
                with self.subTest(skill=skill["name"]):
                    root = ROOT / skill["path"]
                    entry = skill["example"]
                    self.assertIn(entry, skill["files"])
                    self.assertIn(f"]({entry})", (root / "SKILL.md").read_text(encoding="utf-8"))
                    for path in skill["files"]:
                        if path.endswith(".py"):
                            compile((root / path).read_bytes(), path, "exec")

    def test_design_is_standalone(self):
        self.invoke("design", "--dest", "design-only")
        target = self.work / "design-only"
        names = {"design-domain-model", "design-service-boundaries"}
        self.assertEqual({path.name for path in target.iterdir()}, names)
        for group in self.catalog:
            if group["name"] != "design":
                self.assertFalse(names.intersection(item["name"] for item in group["skills"]))
                continue
            for skill in group["skills"]:
                entry = target / skill["name"] / skill["example"]
                result = subprocess.run(
                    [sys.executable, "-B", str(entry)], cwd=self.work, text=True, capture_output=True,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("OK", result.stderr)

    def test_single_export_can_run_on_its_own(self):
        self.invoke("design-python-code", "--dest", "local")
        pricing = self.work / "local/design-python-code/examples/pricing"
        result = subprocess.run(
            [sys.executable, "-B", str(pricing / "test_quote.py")],
            cwd=self.work, text=True, capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("OK", result.stderr)

    def test_export_and_repeat(self):
        args = ["--all", "--dest", "out/skills", "--agents-dir", "out"]
        self.invoke(*args)
        target = self.work / "out"
        self.assertEqual((target / "AGENTS.md").read_bytes(), (ROOT / "AGENTS.md").read_bytes())
        expected = [s for plugin in self.catalog for s in plugin["skills"]]
        self.assertEqual(len(list((target / "skills").glob("*/SKILL.md"))), len(expected))
        for skill in expected:
            for path in skill["files"]:
                self.assertEqual(
                    (target / "skills" / skill["name"] / path).read_bytes(),
                    (ROOT / skill["path"] / path).read_bytes(),
                )
        self.assertNotIn("Installed:", self.invoke(*args))

    def test_preview_and_selected_export(self):
        args = ["python", "build-llm-agent", "build-python-api", "--dest", "selected"]
        self.invoke(*args, "--dry-run")
        self.assertFalse((self.work / "selected").exists())
        self.invoke(*args)
        expected = {s["name"] for plugin in self.catalog if plugin["name"] == "python" for s in plugin["skills"]}
        self.assertEqual({p.name for p in (self.work / "selected").iterdir()}, expected | {"build-llm-agent"})
        self.assertFalse((self.work / "AGENTS.md").exists())

    def test_no_overwrite(self):
        rules = self.work / "AGENTS.md"
        rules.write_bytes(b"custom rules")
        self.invoke("--all", "--dest", "out", "--agents-dir", ".", ok=False)
        self.assertEqual(rules.read_bytes(), b"custom rules")
        self.assertFalse((self.work / "out").exists())
        self.invoke("design-python-code", "--dest", "out")
        existing = self.work / "out/design-python-code/SKILL.md"
        existing.write_bytes(b"custom text")
        self.invoke("python", "--dest", "out", ok=False)
        self.assertEqual(existing.read_bytes(), b"custom text")
        self.assertFalse((self.work / "out/build-python-api").exists())

    def test_unknown_name_does_not_write(self):
        self.invoke("../x", "--dest", "out", ok=False)
        self.assertFalse((self.work / "out").exists())


if __name__ == "__main__":
    unittest.main()
