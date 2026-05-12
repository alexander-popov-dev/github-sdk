import logging
from typing import Any

from core.base.client import BaseClient
from core.base.dto import RequestDTO
from core.base.storage import BaseStorage
from platforms.github.endpoints import get_repo_url, get_user_repos_url, get_user_url

logger = logging.getLogger(__name__)


class GitHubService:
    """Service class for GitHub API interactions."""

    def __init__(self, client: BaseClient, storage: BaseStorage) -> None:
        """Wire the HTTP client and the cache storage together."""
        self._client = client
        self._storage = storage

    def fetch_user(self, username: str) -> None:
        """Fetch user data from GitHub and store it."""
        request_dto = RequestDTO(method="GET", url=get_user_url(username=username))
        response = self._client.fetch(request_dto=request_dto)
        self._create_or_update(key=f"user:{username}", value=response.data)

    def fetch_user_repos(self, username: str) -> None:
        """Fetch user repositories from GitHub and store them."""
        request_dto = RequestDTO(method="GET", url=get_user_repos_url(username=username))
        response = self._client.fetch(request_dto=request_dto)
        self._create_or_update(key=f"repos:{username}", value=response.data)

    def fetch_repo(self, owner: str, repo: str) -> None:
        """Fetch repository data from GitHub and store it."""
        request_dto = RequestDTO(method="GET", url=get_repo_url(owner=owner, repo=repo))
        response = self._client.fetch(request_dto=request_dto)
        self._create_or_update(key=f"repo:{owner}/{repo}", value=response.data)

    def _create_or_update(self, key: str, value: dict[str, Any] | None) -> None:
        """Insert or replace ``value`` under ``key``."""
        if self._storage.read(key=key) is None:
            self._storage.create(key=key, value=value)
            logger.info("Entry %s created successfully", key)
        else:
            self._storage.update(key=key, value=value)
            logger.info("Entry %s updated successfully", key)
