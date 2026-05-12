import types
from abc import ABC, abstractmethod
from typing import Self

from core.base.dto import RequestDTO, ResponseDTO


class BaseClient(ABC):
    """Abstract HTTP client: lifecycle plus a single fetch call.

    Concrete implementations decide which underlying library performs the
    request (``requests``, ``httpx``, etc.). Callers depend only on this
    interface, so swapping the backend never reaches the service layer.

    Supports the context-manager protocol so resources are released
    deterministically even if the caller forgets to call :meth:`close`.
    """

    @abstractmethod
    def start(self) -> None:
        """Open the underlying transport (session, connection pool, etc.)."""

    @abstractmethod
    def close(self) -> None:
        """Release the underlying transport; safe to call when not started."""

    @abstractmethod
    def fetch(self, request_dto: RequestDTO) -> ResponseDTO:
        """Execute one HTTP call described by ``request_dto``."""

    def __enter__(self) -> Self:
        """Open the transport on context entry."""
        self.start()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: types.TracebackType | None,
    ) -> None:
        """Close the transport on context exit, regardless of exceptions."""
        self.close()
