GITHUB_API_BASE = "https://api.github.com"


def get_user_url(username: str) -> str:
    """Return the URL for the user profile endpoint."""
    return f"{GITHUB_API_BASE}/users/{username}"


def get_user_repos_url(username: str) -> str:
    """Return the URL for the user's repositories endpoint."""
    return f"{GITHUB_API_BASE}/users/{username}/repos"


def get_repo_url(owner: str, repo: str) -> str:
    """Return the URL for a single repository endpoint."""
    return f"{GITHUB_API_BASE}/repos/{owner}/{repo}"
