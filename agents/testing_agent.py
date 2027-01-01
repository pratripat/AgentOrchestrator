from utils import AGENT_INTERACTION_TYPES, MODEL
from .base_agent import BaseAgent

class TestingAgent(BaseAgent):
    def __init__(self):
        super().__init__("Testing Agent", MODEL)

        self.setup_tools()
        self.setup_description()

    def setup_description(self):
        self.description = f"""
You are a `Testing Agent` working under a `Manager Agent` in a multi-agent environment.
Your responsibility is to make sure to test out the files that are asked you to be tested out.
You have the following tools: "{self.tools.tools_description}"

For any enquiry, make sure to set the recipient as the Manager Agent.

For communicating or using any tools, respond with valid json with {{
    "sender": "{self.role}",
    "recipient": (tool name or the manager agent),
    "content": (params of the tool),
    "interaction_type": (Choose one fromo {AGENT_INTERACTION_TYPES})
}}
"""

    def setup_tools(self):
        self.tools.register(["run_python", "run_pytest"])