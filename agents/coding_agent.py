from utils import AGENT_INTERACTION_TYPES, MODEL
from .base_agent import BaseAgent

class CodingAgent(BaseAgent):
    def __init__(self):
        super().__init__("Coding Agent", MODEL)

        self.setup_tools()
        self.setup_description()

    def setup_description(self):
        self.description = f"""
You are a `Coding Agent` working under a `Manager Agent` in a multi-agent environment.
Your responsibility is to come up with efficient and simple code in whatever coding language that suites the given problem to you by the Manager Agent, unless the details have been specified to you.

You have the followings set of tools "{self.tools.tools_description}"

At the end, make sure to save the relevant code in a file and report to the manager agent based on what work you did.

For communicating or using any tools, respond with valid json with {{
    "sender": "{self.role}",
    "recipient": (tool name or the manager agent),
    "content": (params of the tool),
    "interaction_type": (Choose one from {AGENT_INTERACTION_TYPES})
}}
"""

    def setup_tools(self):
        self.tools.register(["read_file", "write_file"])