from typing import Any

from core.base.storage import BaseStorage


class InMemoryStorage(BaseStorage):
    """Dict-backed storage that lives for the lifetime of the process.

    Data is held in a plain ``dict`` attached to the instance, so it
    persists only while the instance is reachable and the program runs.
    Suitable for sandboxes, tests, and short-lived caches; not for
    anything that needs to survive a restart.
    """

    def __init__(self) -> None:
        """Initialise an empty in-memory store."""
        self._storage: dict[str, Any] = {}

    def create(self, key: str, value: Any) -> None:
        """Insert ``value`` under ``key``; raise if ``key`` is taken."""
        if key in self._storage:
            raise KeyError(f"Key {key!r} already exists")
        self._storage[key] = value

    def read(self, key: str) -> Any | None:
        """Return the value under ``key`` or ``None`` if missing."""
        return self._storage.get(key)

    def update(self, key: str, value: Any) -> None:
        """Replace the value under an existing ``key``; raise if missing."""
        if key not in self._storage:
            raise KeyError(f"Key {key!r} not found")
        self._storage[key] = value

    def delete(self, key: str) -> None:
        """Remove the entry under ``key``; raise if missing."""
        if key not in self._storage:
            raise KeyError(f"Key {key!r} not found")
        self._storage.pop(key)

    def list(self) -> dict[str, Any]:
        """Return a shallow copy of the entire store."""
        return self._storage.copy()
