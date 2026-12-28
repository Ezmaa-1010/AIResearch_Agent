from crewai.tools import tool
from ddgs import DDGS


@tool("web_search")
def web_search(query: str) -> str:
    """Search the web with DuckDuckGo. Input is a short search query."""
    try:
        results = DDGS().text(query, max_results=5)
    except Exception as error:
        return f"Search failed: {error}"

    if not results:
        return "No results found. Try a different query."

    # Keep each result short to stay inside Groq's free token limit
    return "\n\n".join(
        f"Title: {r.get('title', '')}\n"
        f"URL: {r.get('href', '')}\n"
        f"Summary: {r.get('body', '')[:300]}"
        for r in results
    )
