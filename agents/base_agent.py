from utils import get_response
from tools.tool_registry import ToolRegistry

class BaseAgent:
    def __init__(self, role, model):
        self.role = role
        self.model = model
        self.tools = ToolRegistry()
        self.tools_description = {}
        
        self.setup_base_tools()

    def set_description(self, details=""):
        self.description =  f"""
            You are a `{self.role}` in a multi-agent orchestration environment. You will be working under `Manager Agent` who will be assigning you tasks and relevant information necessary for coming up with the relevant results. If you have any questions, you can ask it to the manager.

            {details} 

            The set of tools you can use are {self.tools_description}. 

            For communicating or using any tools, respond with valid json with `tool_name`: _ and `params`: _

            You can only use one tool at a time. After the output of a tool, you may use the same tool or another again using the same valid json format.
        """
        print(self.role, ":", self.description)
        print("\n\n")

    def setup_base_tools(self):
        self.tools_description["final_response"] = {
            "params": {
                "message": "The final result to be sent"
            },
            "output": ""
        }
        self.tools_description["enquire"] = {
            "params": {
                "message": "The question you want to enquire about"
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