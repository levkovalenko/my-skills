import unittest
from uuid import UUID

from package import InvalidPackage, Package, Part, VerifiedPart


class PackageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.key = UUID(int=1)
        self.data = Part("values.csv", "a" * 64)
        self.schema = Part("columns.json", "b" * 64)
        self.parts = (self.data, self.schema)
        self.registered = Package.register(self.key, self.parts)

    def test_duplicate_delivery_cannot_replace_the_second_file(self) -> None:
        proof = VerifiedPart(self.key, self.data)
        partial = self.registered.confirm(proof)
        self.assertEqual(partial.confirm(proof), partial)
        self.assertFalse(partial.ready)
        self.assertFalse(self.registered.verified)
        self.assertTrue(partial.confirm(VerifiedPart(self.key, self.schema)).ready)

    def test_order_does_not_change_the_result(self) -> None:
        first = VerifiedPart(self.key, self.data)
        second = VerifiedPart(self.key, self.schema)
        forward = self.registered.confirm(first).confirm(second)
        backward = self.registered.confirm(second).confirm(first)
        self.assertEqual(forward, backward)
        self.assertEqual(forward.confirm(first), forward)

    def test_foreign_proofs_are_rejected(self) -> None:
        for proof in (
            VerifiedPart(UUID(int=2), self.data),
            VerifiedPart(self.key, Part("values.csv", "c" * 64)),
            VerifiedPart(self.key, Part("unknown.csv", "a" * 64)),
        ):
            with self.subTest(proof=proof), self.assertRaises(InvalidPackage):
                self.registered.confirm(proof)

    def test_ambiguous_or_empty_manifest_is_rejected(self) -> None:
        alias = Part("VALUES.csv", "c" * 64)
        for parts in ((), (self.data, self.data), (self.data, alias)):
            with self.subTest(parts=parts), self.assertRaises(InvalidPackage):
                Package.register(self.key, parts)

    def test_restoring_inconsistent_state_fails(self) -> None:
        with self.assertRaises(InvalidPackage):
            Package(self.key, frozenset({self.data}), frozenset({self.schema}))

    def test_bad_file_description_is_rejected(self) -> None:
        for name, digest in (("../data.csv", "a" * 64), ("data.csv", "invalid")):
            with self.subTest(name=name), self.assertRaises(InvalidPackage):
                Part(name, digest)


if __name__ == "__main__":
    unittest.main()
