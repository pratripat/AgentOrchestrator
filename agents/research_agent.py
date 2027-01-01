from utils import AGENT_INTERACTION_TYPES, MODEL
from datetime import datetime, timezone
from .base_agent import BaseAgent

class ResearchAgent(BaseAgent):
    def __init__(self):
        super().__init__("Research Agent", MODEL)

        self.setup_tools()
        self.setup_description()

    def setup_tools(self):
        self.tools.register(["search_web", "read_webpage"])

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

You have the following set of tools {self.tools.tools_description}

For communicating or using any tools, respond with valid json with {{
    "sender": "{self.role}",
    "recipient": (tool name or the manager agent)
    "content": (params of the tool),
    "interaction_type": Choose one from {AGENT_INTERACTION_TYPES},
}}
        """

    def curr_date(self):
        return datetime.now(timezone.utc).strftime("%B %d, %Y")