import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

GRAPHQL_URL = "https://api.github.com/graphql"
TEMPLATE_PATH = Path("banner.template.svg")
OUTPUT_PATH = Path("banner.svg")


def graphql_query(query: str, variables: dict, token: str) -> dict:
    payload = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "banner-stats-updater",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"Erro HTTP {exc.code} na API GraphQL: {detail}") from exc

    if "errors" in body:
        raise SystemExit(f"Erro GraphQL: {body['errors']}")
    return body["data"]


def fetch_profile_and_stars(login: str, token: str) -> tuple[int, int, int, int]:
    query = """
    query($login: String!, $cursor: String) {
      user(login: $login) {
        createdAt
        followers {
          totalCount
        }
        repositories(
          first: 100
          ownerAffiliations: OWNER
          isFork: false
          privacy: PUBLIC
          after: $cursor
        ) {
          totalCount
          pageInfo {
            hasNextPage
            endCursor
          }
          nodes {
            stargazerCount
          }
        }
      }
    }
    """
    cursor = None
    total_stars = 0
    total_repos = 0
    followers = 0
    created_year = None

    while True:
        data = graphql_query(query, {"login": login, "cursor": cursor}, token)
        user = data.get("user")
        if not user:
            raise SystemExit(f"Usuário '{login}' não encontrado.")

        if created_year is None:
            created_year = int(user["createdAt"][:4])
            followers = user["followers"]["totalCount"]
            total_repos = user["repositories"]["totalCount"]

        repos = user["repositories"]
        total_stars += sum(node["stargazerCount"] for node in repos["nodes"] if node)

        if not repos["pageInfo"]["hasNextPage"]:
            break
        cursor = repos["pageInfo"]["endCursor"]

    return created_year, total_repos, total_stars, followers


def fetch_total_commits(login: str, start_year: int, token: str) -> int:
    query = """
    query($login: String!, $from: DateTime!, $to: DateTime!) {
      user(login: $login) {
        contributionsCollection(from: $from, to: $to) {
          totalCommitContributions
          restrictedContributionsCount
        }
      }
    }
    """
    now = datetime.now(timezone.utc)
    total_commits = 0

    for year in range(start_year, now.year + 1):
        date_from = f"{year}-01-01T00:00:00Z"
        if year == now.year:
            date_to = now.strftime("%Y-%m-%dT%H:%M:%SZ")
        else:
            date_to = f"{year}-12-31T23:59:59Z"

        data = graphql_query(
            query,
            {"login": login, "from": date_from, "to": date_to},
            token,
        )
        contrib = data["user"]["contributionsCollection"]
        total_commits += (
            contrib["totalCommitContributions"]
            + contrib["restrictedContributionsCount"]
        )

    return total_commits


def main() -> None:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    login = os.environ.get("GITHUB_USER", "").strip()

    if not token or not login:
        raise SystemExit("Defina GITHUB_TOKEN e GITHUB_USER.")

    start_year, repos, stars, followers = fetch_profile_and_stars(login, token)
    commits = fetch_total_commits(login, start_year, token)

    svg = TEMPLATE_PATH.read_text(encoding="utf-8")
    replacements = {
        "{{REPOS}}": f"{repos:,}",
        "{{STARS}}": f"{stars:,}",
        "{{COMMITS}}": f"{commits:,}",
        "{{FOLLOWERS}}": f"{followers:,}",
    }
    for placeholder, value in replacements.items():
        if placeholder not in svg:
            raise SystemExit(
                f"Placeholder '{placeholder}' não encontrado em {TEMPLATE_PATH}."
            )
        svg = svg.replace(placeholder, value)

    OUTPUT_PATH.write_text(svg, encoding="utf-8")
    print(
        f"Atualizado {OUTPUT_PATH}: "
        f"repos={repos}, stars={stars}, commits={commits}, followers={followers}"
    )


if __name__ == "__main__":
    main()
