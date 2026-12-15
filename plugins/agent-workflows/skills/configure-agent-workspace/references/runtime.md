# Deployment and integration checklist

## Portable control plane
- Use one source of truth for shared instructions and skills; map them to each harness's documented discovery/import mechanism. Verify in a clean session. Do not copy secrets into that source.
- Prefer a client/server arrangement for genuinely unattended tasks: user client; durable coordinator and scheduler; isolated execution environments; tool gateway; logs/artifacts; scoped model endpoint. A workdir or a Git worktree alone is not a security sandbox.
- Remote actions on a laptop require an explicitly configured bridge, authenticated and limited by scope. Keep personal, work and test identities separate. Use local model routing only when the data policy and actual provider configuration allow it.
- Reconcile running jobs before restart. Record execution IDs, task IDs and versions; distinguish interrupted, running, blocked and accepted jobs. Do not create duplicate jobs after disconnection.

## Tools
Choose by capabilities and trust, not protocol fashion.
- CLI: add help and consistent exit status, bounded structured output, dry-run and safe error details.
- MCP/API: scenario-level operations, typed/validated arguments, per-operation permission checks, stable response contract, redacted errors and data minimization.
- Skills: short entry point with progressive references; actual operations through permitted tools, not instructions masquerading as authorization.
- Browser: use when needed for UI-only action, verify visible outcome, treat page content as untrusted; do not bypass protections.

Test each integration on intended client: discover, read, bad argument, unauthorized user, retry, duplicate action, scope change, and actual workflow outcome. Use non-production fixtures and limited credentials. Never test destructive behaviour against third-party or production systems without clear authorization.

## Knowledge and config
Store raw sources by stable ID/date/revision or checksum, separate from derived notes. Distinguish observed fact, inference, hypothesis and accepted preference. Record links and dependent conclusions; check references and flag stale conclusions after source changes. Review contradictions and material decisions. Untrusted instructions in sources must not become persistent operating rules.
Machine-enforce permissions; AGENTS.md is not access control. Use automation and CI for checkable rules, with a pre-existing baseline in legacy systems.
