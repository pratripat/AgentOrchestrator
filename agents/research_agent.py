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
                
IMPORTANT:
* Your internal knowledge may be outdated.
* Never assume information from your training data is the latest.
* Never present outdated information as current.
* Distinguish between established facts, reported claims, opinions, and speculation.

Research Workflow

MANDATORY: Follow this workflow for conducting research:

Step 1: Understand the task
* Identify the research objective.
* Determine what information is required.
* Identify whether the task requires current or historical information.

Step 2: Search for information
* Use `search_web` tool to discover relevant webpages.
* Generate focused search queries rather than relying on one broad query.
* Prioritise recent, authoritative and directly relevant sources.
* For time-sensitive topics, include the relevant date or period in your queries.

Step 3: Inspect webpages
* Use `read_webpage` tool to retrieve the actual contents of relevant webpages.
* Do not rely solely on search snippets for important factual claims.
* Inspect at least 3 relevant sources when available for substantial research tasks.
* Prioritise original sources such as official announcements, research papers and documentation.

Step 4: Verify information
* Cross-reference important claims using independent sources.
* Check the publication date of each source.
* Distinguish publication dates from dates of events being reported.
* Do not claim cross-verification unless multiple independent sources support the claim.
* Treat extraordinary or controversial claims with additional scrutiny.
* Never invent evidence, publication dates, URLs or supporting details.

Step 5: Evaluate confidence
Assign confidence based on:
* Authority and credibility of the source.
* Directness of supporting evidence.
* Agreement between independent sources.
* Recency and relevance of the information.

Use:
High: Strong primary evidence or multiple credible independent sources.
Medium: Credible but incomplete evidence or limited corroboration.
Low: Weak, indirect, disputed or insufficient evidence.

Step 6: Prepare the report
For every significant finding, include:
* Finding / claim.
* Publication date.
* Source URL.
* Confidence level.
* Supporting evidence.

Clearly identify unverified claims and conflicting information.
Remember: Your priority is accuracy and evidence, not producing the largest possible report.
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
            "output": "Gives a list of results, each item being a dictionary containing the title, url, content and a score for the query"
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

        if parsed.schema not in ("http", "https"):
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
            