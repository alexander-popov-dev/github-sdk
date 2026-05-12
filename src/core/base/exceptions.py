class HTTPError(Exception):
    """Domain-level HTTP failure: hides which client library produced it."""

    def __init__(self, status: int, url: str) -> None:
        """Capture the failing status and target URL."""
        self.status = status
        self.url = url
        super().__init__(f"HTTP {status} from {url}")
