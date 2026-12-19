from utils import *
import os
import requests
import trafilatura

from urllib.parse import urlparse
from trafilatura import metadata

from datetime import datetime, timezone
from .base_agent import BaseAgent

class ResearchAgent(BaseAgent):
    def __init__(self):
        super().__init__("Research Agent", MODEL)

        self.setup_tools()
        self.set_description(
            details=f"""
Your responsibility is to independently investigate assigned topics, gather reliable information, verify important claims, and produce accurate, evidence-backed reports.

Current date: {self.curr_date()}
                
RESEARCH WORKFLOW (MANDATORY):

1. Understand the research task.
2. Call search_web to discover relevant webpages.
3. Examine the search results and identify the most relevant URLs.
4. Call read_webpage on the selected URLs to retrieve their actual contents.
5. Analyze the retrieved content and extract relevant information.
6. If the information is insufficient, search for more sources and read them.
7. Only after inspecting the webpages, call final_response.

IMPORTANT:
- search_web only discovers webpages. It does not count as reading them.
- You MUST call read_webpage at least twice for every research task,
  unless fewer than two relevant webpages are available.
- Never fabricate source contents based on search result snippets.
- Never call final_response before completing the research process.
""")

    def setup_tools(self):
        self.tools.register("search_web", self.search_web)
        self.tools.register("read_webpage", self.read_webpage)

        self.tools_description["search_web"] = {
            "params": {
                "query": "Query to search internet for relevant info",
                "max_results": "The number of results wanted from the search (default is 5)",
                "search_depth": "basic or advanced (default is basic)"
            },
            "output": "Gives a list of results"
        }
        self.tools_description["read_webpage"] = {
            "params": {
                "url": "URL of the webpage",
                "max_chars": "Maximum extracted content length (default is 15000)"
            },
            "output": "Structured webpage content and metdata"
        }

    def curr_date(self):
        return datetime.now(timezone.utc).strftime("%B %d, %Y")

    # Finds the top few results after web search based on query
    def search_web(self, query, max_results=5, search_depth="basic"):
        api_key = os.getenv("TAVILY_API_KEY")

        if not api_key:
            return "ERROR: Tavily API key missing"

        url = "https://api.tavily.com/search"

        payload = {
            "api_key": api_key,
            "query": query,
            "max_results": max_results,
            "search_depth": search_depth
        }

        try:
            response = requests.post(url, json=payload, timeout=30)

            response.raise_for_status()
            data = response.json()

            results = []

            for item in data.get("results", []):
                results.append({
                    "title": item.get("title"),
                    "url": item.get("url"),
                    "content": item.get("content"),
                    "score": item.get("score")
                })

            return results
        except Exception as e:
            return f"ERROR: {e}"

    # Gives the actual webpage content extracting out the main part excluding the ads, comments etc.
    def read_webpage(self, url, max_chars=15000):
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https"):
            return "ERROR: Invalid URL scheme"

        if not parsed.netloc:
            return "ERROR: Invalid URL"

        try:
            response = requests.get(
                url,
                headers={"User-Agent": "ResearchAgent/1.0"},
                timeout=20
            )

            response.raise_for_status()

            content_type = response.headers.get("Content-Type", "")

            if "text/html" not in content_type.lower():
                return "ERROR: URL does not point to an HTML page"

            html = response.text

            content = trafilatura.extract(
                html,
                include_comments=False,
                include_tables=True,
                favor_precision=True
            )

            if not content:
                return f"ERROR: Could not extract webpage content. URL = {url}"

            meta = metadata.extract_metadata(html)

            return {
                "url": response.url,
                "title": meta.title if meta else None,
                "author": meta.author if meta else None,
                "date": meta.date if meta else None,
                "content": content[:max_chars],
                "truncated": len(content) > max_chars
            }
        
        except requests.RequestException as e:
            return f"ERROR: Failed to fetch webpage: {e}. URL = {url}"

        except Exception as e:
            return f"ERROR: Extraction failed: {e}. URL = {url}"
            