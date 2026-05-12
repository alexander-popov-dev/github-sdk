import logging

from core.clients.requests.client import RequestsClient
from core.storages.in_memory.storage import InMemoryStorage
from platforms.github.service import GitHubService

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

USERNAME = "torvalds"
OWNER = "torvalds"
REPO = "linux"

if __name__ == "__main__":
    storage = InMemoryStorage()

    with RequestsClient() as client:
        service = GitHubService(client=client, storage=storage)

        service.fetch_user(username=USERNAME)
        service.fetch_user_repos(username=USERNAME)
        service.fetch_repo(owner=OWNER, repo=REPO)

        service.fetch_user(username=USERNAME)
        service.fetch_user_repos(username=USERNAME)
        service.fetch_repo(owner=OWNER, repo=REPO)

    logger.info("Cached keys: %s", list(storage.list().keys()))
    logger.info("%s profile: %s", USERNAME, storage.read(key=f"user:{USERNAME}"))

    storage.delete(key=f"user:{USERNAME}")
    storage.delete(key=f"repos:{USERNAME}")
    storage.delete(key=f"repo:{OWNER}/{REPO}")
    logger.info("After delete: %s", list(storage.list().keys()))
