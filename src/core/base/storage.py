from abc import ABC, abstractmethod
from typing import Any


class BaseStorage(ABC):
    """Abstract key-value storage contract with strict CRUD semantics.

    Concrete implementations decide where the data lives (memory, file, DB);
    the contract is intentionally minimal and ignorant of value shape.

    Strictness is the point: ``create`` and ``update`` refuse to silently
    behave like an upsert. Callers that need lenient semantics should build
    them on top (e.g. catch ``KeyError`` or add a dedicated ``upsert``).
    """

    @abstractmethod
    def create(self, key: str, value: Any) -> None:
        """Insert a new entry under ``key``.

        Raises:
            KeyError: if ``key`` already exists. Callers must decide whether
                this is a conflict or a signal to call :meth:`update` instead.
        """

    @abstractmethod
    def read(self, key: str) -> Any | None:
        """Return the value stored under ``key`` or ``None`` if absent.

        Absence is a normal outcome, not an error, hence no exception.
        """

    @abstractmethod
    def update(self, key: str, value: Any) -> None:
        """Replace the value stored under an existing ``key``.

        Raises:
            KeyError: if ``key`` does not exist. Refusing to create
                phantom records keeps storage invariants honest.
        """

    @abstractmethod
    def delete(self, key: str) -> None:
        """Remove the entry stored under ``key``.

        Raises:
            KeyError: if ``key`` does not exist.
        """

    @abstractmethod
    def list(self) -> dict[str, Any]:
        """Return a snapshot of all entries.

        Implementations must return a copy so callers cannot mutate
        the underlying state.
        """
