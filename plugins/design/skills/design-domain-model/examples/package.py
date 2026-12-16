"""Приём пакета. Файлы проверяет хранилище, модель получает результаты проверок."""
import re
from dataclasses import dataclass, replace
from uuid import UUID


class InvalidPackage(ValueError):
    """Пакет или подтверждение нарушает договорённость с отправителем."""


@dataclass(frozen=True)
class Part:
    name: str
    sha256: str

    def __post_init__(self) -> None:
        if not self.name.strip() or self.name in {".", ".."} or "/" in self.name or "\\" in self.name:
            raise InvalidPackage("Expected a file name without directories")
        if not re.fullmatch(r"[a-f0-9]{64}", self.sha256):
            raise InvalidPackage("Expected a lowercase SHA-256 digest")


@dataclass(frozen=True)
class VerifiedPart:
    package_id: UUID
    part: Part


@dataclass(frozen=True)
class Package:
    """Состав фиксирован при регистрации. Новый состав получает новый ID."""

    id: UUID
    expected: frozenset[Part]
    verified: frozenset[Part] = frozenset()

    def __post_init__(self) -> None:
        if not self.expected or not self.verified <= self.expected:
            raise InvalidPackage("Missing manifest or unexpected confirmation")
        if len({item.name.casefold() for item in self.expected}) != len(self.expected):
            raise InvalidPackage("Ambiguous file names")

    @classmethod
    def register(cls, package_id: UUID, parts: tuple[Part, ...]) -> "Package":
        unique = frozenset(parts)
        if len(unique) != len(parts):
            raise InvalidPackage("Repeated manifest entry")
        return cls(package_id, unique)

    @property
    def ready(self) -> bool:
        return self.verified == self.expected

    def confirm(self, proof: VerifiedPart) -> "Package":
        if proof.package_id != self.id or proof.part not in self.expected:
            raise InvalidPackage("Confirmation does not match the manifest")
        if proof.part in self.verified:
            return self
        return replace(self, verified=self.verified | {proof.part})
