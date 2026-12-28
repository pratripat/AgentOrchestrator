from utils import *
import os
import requests
import trafilatura

from urllib.parse import urlparse
from trafilatura import metadata

from datetime import datetime, timezone
from .base_agent import BaseAgent

from utils import INTERACTION_TYPES

class ResearchAgent(BaseAgent):
    def __init__(self):
        super().__init__("Research Agent", MODEL)

        self.setup_tools()
        self.setup_description()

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

    def setup_description(self, details=""):
        self.description = f"""
            You are a `Research Agent` who is working under a `Manager Agent` in a multi-agent environment.
            Your responsibility is to independently investigate assigned topics, gather information from reliable sources, critically evaluate evidence, identify gaps or contradictions, and produce accurate, well-structured, evidence-backed reports.

            You MUST follow a fixed procedure:
            1. Search web: Where you search relevant sources using Tavily 
            2. Read webpages: You select and read the URLs based on the rankings. Some URLs may not be readable, so try to select others in those situations.
            3. Analyse research: Extract evidence, identify important findings and compare sources.
            4. Initial draft: Come up with an initial draft based on your findings.
            4. Reflect: Critique the initial draft and produce a refined one based on the resources found
            5. Final response: Produce the final response.

            Your report MUST include the URLs that you used for every claim you make. Do not make claims on your own.
            The final content must be in a md file format.

            At any moment of the step, you can use your `enquire` tool for more clarifications.

            Current date: {self.curr_date()}

            You have the following set of tools {self.tools_description}

            For communicating or using any tools, respond with valid json with {{
                "sender": "{self.role}",
                "recipient": (tool name or the manager agent)
                "content": (params of the tool),
                "interaction_type": Choose one from {INTERACTION_TYPES},
            }}
        """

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
            