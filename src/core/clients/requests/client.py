import logging

import requests

from core.base.client import BaseClient
from core.base.dto import RequestDTO, ResponseDTO
from core.base.exceptions import HTTPError

logger = logging.getLogger(__name__)


class RequestsClient(BaseClient):
    """HTTP client built on top of :mod:`requests`.

    Maintains a single :class:`requests.Session` across calls so connection
    pooling and (optional) proxy settings are reused.
    """

    def __init__(self, proxy: str | None = None) -> None:
        """Configure proxy if provided; the session is opened in :meth:`start`."""
        self._session: requests.Session | None = None
        self._proxies: dict[str, str] = {"http": proxy, "https": proxy} if proxy else {}

    def start(self) -> None:
        """Open the underlying :class:`requests.Session` and apply proxy settings."""
        self._session = requests.Session()

        if self._proxies:
            self._session.proxies.update(self._proxies)

        logger.info("Requests session started. With proxy: %s", bool(self._proxies))

    def close(self) -> None:
        """Close the underlying :class:`requests.Session` if it was opened."""
        if self._session:
            self._session.close()

        logger.info("Requests session successfully stopped")

    def fetch(self, request_dto: RequestDTO) -> ResponseDTO:
        """Execute one HTTP call described by ``request_dto``.

        Raises:
            RuntimeError: if the client was not started via :meth:`start`
                or the context-manager protocol.
            HTTPError: if the server responded with a non-2xx status,
                so callers never see the underlying ``requests`` exception.
        """
        if self._session is None:
            raise RuntimeError("Client is not started")

        response = self._session.request(
            method=request_dto.method,
            url=request_dto.url,
            headers=request_dto.headers,
            params=request_dto.params,
            json=request_dto.json,
            timeout=request_dto.timeout,
        )

        if not response.ok:
            raise HTTPError(status=response.status_code, url=request_dto.url)

        return ResponseDTO(
            url=response.url,
            status=response.status_code,
            data=response.json() if response.content else None,
        )
