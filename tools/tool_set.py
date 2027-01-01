class ToolSet:
    def __init__(self):
        self.funcs = {
            "read_file": self.read_file,
            "write_file": self.write_file,
            "search_web": self.search_web,
            "read_webpage": self.read_webpage
        }
        self.funcs_description = {
            "read_file": {
                "params": {
                    "filename": "Filename to be read"
                },
                "output": "The content of the file or the error while reading it"
            },
            "write_file": {
                "params": {
                    "filename": "Filename in which content has to be written",
                    "content": "The actual content that will be written in this file"
                },
                "output": "Whether the content was written successfully or not"
            },
            "search_web": {
                "params": {
                    "query": "Query to search internet for relevant info",
                    "max_results": "The number of results wanted from the search (default is 5)",
                    "search_depth": "basic or advanced (default is basic)"
                },
                "output": "Gives a list of results"
            },
            "read_webpage": {
                "params": {
                    "url": "URL of the webpage",
                    "max_chars": "Maximum extracted content length (default is 15000)"
                },
                "output": "Structured webpage content and metdata"
            },
            "enquire": {
                "params": {
                    "message": "Question you want to ask or clarify"
                },
                "output": ""
            },
            "final_response": {
                "params": {
                    "message": "The final result to be sent"
                },
                "output": ""
            },
            "placeholder": {
                "params": "",
                "output": ""
            }
        }
    
    def get_func(self, func_name):
        func = self.funcs.get(func_name, self.placeholder_func)
        func_desc = self.funcs_description.get(func_name, self.funcs_description["placeholder"])
        
        return (func, func_desc)

    def placeholder_func(self, **_):
        print("Placeholder func!")
    
    # Can read the content of a file from the output folder 
    def read_file(self, filename):
        from utils import OUTPUT_FOLDER

        try: 
            with open(f"{OUTPUT_FOLDER}/{filename}", "r") as f:
                content = f.read()
                f.close()
                return content
        except Exception as e:
            return e
    
    # Write some content in a file in the output folder
    def write_file(self, filename, content):
        from utils import OUTPUT_FOLDER

        try:
            with open(f"{OUTPUT_FOLDER}/{filename}", "w") as f:
                f.write(content)
                f.close()
                return f"Saved {content} in the file {filename}"
        except Exception as e:
            return e
    
    # Finds the top few results after web search based on query
    def search_web(self, query, max_results=5, search_depth="basic"):
        import os
        import requests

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
        import requests
        import trafilatura
        from urllib.parse import urlparse
        from trafilatura import metadata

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