from utils import get_response
from tools.tool_registry import ToolRegistry

class BaseAgent:
    def __init__(self, role, model):
        self.role = role
        self.model = model
        self.tools = ToolRegistry()
        self.tools_description = {}
        self.description = "Satisfy the request given"

        self.setup_base_tools()
    
    def setup_base_tools(self):
        self.tools_description["final_response"] = {
            "params": {
                "message": "The message you want to send to the user"
            },
            "output": ""
        }

    def communicate(self, interactions):
        print(f"[{self.role}] thinking...")

        prompt = self.gen_prompt(interactions)

        response = get_response(prompt, self.model)

        return response

    def gen_prompt(self, interactions):
        return f"{self.description}. These are the instructions that you have had till now: {interactions}"