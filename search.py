from duckduckgo_search import DDGS

def fetch_sector_news(sector: str) -> str:
    with DDGS() as ddgs:
        results = ddgs.text(
            f"India {sector} sector market trade opportunities",
            max_results=5
        )
        return "\n".join(r["body"] for r in results)
