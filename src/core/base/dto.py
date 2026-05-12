from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class RequestDTO:
    """Describes a single HTTP call independently of any client library.

    Field names mirror the conventional ``requests``/``httpx`` parameters so
    callers fluent in those libraries can populate the DTO from memory.
    """

    url: str
    method: str
    headers: dict[str, str] | None = None
    params: dict[str, Any] | None = None
    json: dict[str, Any] | None = None
    timeout: float | None = None


@dataclass(frozen=True, slots=True)
class ResponseDTO:
    """Carries the parsed result of a successful HTTP call."""

    url: str
    status: int
    data: dict[str, Any] | None = None
