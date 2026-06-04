import os
import re
import httpx
from langchain_core.tools import tool


SEARXNG_URL = os.getenv("SEARXNG_URL", "http://localhost:8080")


def _fetch_page_text(url: str, client: httpx.Client, max_chars: int = 2000) -> str:
    try:
        r = client.get(url, timeout=8, follow_redirects=True)
        r.raise_for_status()
        text = r.text
        # Strip tags and collapse whitespace
        text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"\s+", " ", text).strip()
        return text[:max_chars]
    except Exception:
        return ""


@tool
def web_search(query: str) -> str:
    """Search the web using SearXNG. Returns titles, URLs, snippets, and page content for the top results."""
    try:
        response = httpx.get(
            f"{SEARXNG_URL}/search",
            params={"q": query, "format": "json", "language": "ro-RO"},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
    except httpx.HTTPError as e:
        return f"Search failed: {e}"

    results = data.get("results", [])
    if not results:
        return "No results found."

    lines = []
    with httpx.Client(headers={"User-Agent": "Mozilla/5.0"}) as client:
        for r in results[:5]:
            title = r.get("title", "No title")
            url = r.get("url", "")
            snippet = r.get("content", "")
            page_text = _fetch_page_text(url, client) if url else ""
            block = f"**{title}**\n{url}\nSnippet: {snippet}"
            if page_text:
                block += f"\nContent: {page_text}"
            lines.append(block)

    return "\n\n".join(lines)
