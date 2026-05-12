# GitHub SDK

A small SDK that fetches data from the GitHub REST API and caches it in an
in-memory CRUD store. Built as a code challenge focused on layered architecture
and clean abstractions over a real third-party API.

## Layout

```
src/
├── core/
│   ├── base/                # abstractions and DTOs
│   │   ├── client.py        # BaseClient
│   │   ├── storage.py       # BaseStorage
│   │   ├── dto.py           # RequestDTO / ResponseDTO
│   │   └── exceptions.py    # HTTPError
│   ├── clients/
│   │   └── requests/        # BaseClient impl on top of `requests`
│   └── storages/
│       └── in_memory/       # BaseStorage impl backed by a dict
└── platforms/
    └── github/              # GitHub-specific code
        ├── endpoints.py     # URL builders
        └── service.py       # GitHubService — orchestrates client + storage
main.py                      # demo: fetch a user, their repos, and one repo
```

The `core` package knows nothing about GitHub; the `platforms/github` package
knows nothing about which HTTP library or storage backend is in use.

## Setup

```powershell
poetry install
```

## Run the demo

```powershell
poetry run python main.py
```

The demo:
1. opens a `RequestsClient` and an `InMemoryStorage`;
2. fetches a user profile, their repositories, and a single repository
   (twice each — to exercise both `create` and `update`);
3. reads, deletes, and lists cached entries.

## Linting and type checking

```powershell
poetry run flake8 src/ main.py
poetry run mypy src/ main.py
```

Both must run clean. Configuration lives in [setup.cfg](setup.cfg).

## Implemented GitHub endpoints

| Method | URL |
|---|---|
| `fetch_user(username)` | `GET /users/{username}` |
| `fetch_user_repos(username)` | `GET /users/{username}/repos` |
| `fetch_repo(owner, repo)` | `GET /repos/{owner}/{repo}` |

## Notes

- **Storage is volatile.** Data lives for the lifetime of the process. Swap
  `InMemoryStorage` for a different `BaseStorage` implementation (file, Redis,
  etc.) without touching the service layer.
- **Retry is intentionally out of scope.** Network-level retries are best
  delegated to `urllib3.Retry` via an `HTTPAdapter`, or to a library like
  `tenacity`. Adding it would be a wrapping decorator over `BaseClient`.
- **No authentication.** All three endpoints are public; the SDK works without
  a GitHub token. Rate limit is 60 requests per hour per IP.
