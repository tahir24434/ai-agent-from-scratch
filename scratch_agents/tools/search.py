from typing import Literal

from tavily import TavilyClient
import os


def search_web(
    query: str,
    max_results: int = 5,
    topic: Literal["general", "news", "finance"] = "general",
    time_range: Literal["day", "week", "month", "year"] | None = None,
) -> list | str:
    """Search the web using Tavily API.

    Args:
        query: Search query string
        max_results: Maximum number of results to return
        topic: Search topic - 'general', 'news' or 'finance'
        time_range: Time range filter ('day', 'week', 'month', 'year')
    """
    try:
        client = TavilyClient(api_key=os.environ.get("TAVILY_API_KEY"))
        response = client.search(
            query,
            max_results=max_results,
            topic=topic,
            time_range=time_range,
        )
        return response.get("results", [])
    except Exception as e:
        return f"Search error: {str(e)}"
