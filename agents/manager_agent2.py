from utils import *
from .coding_agent import CodingAgent

class ManagerAgent:
    def __init__(self):
        self.role = "Manager Agent"
        self.model = MODEL
        self.agents = {
            "Coding Agent": CodingAgent()
        }
        self.tools_description = {
            "ask_coding_agent": {
                "arguments": {
                    "task": "This is the prompt that you would send this agent for it to understand what it must do"
                }
            }
        }
        self.tools = {
            "ask_coding_agent": self.agents["Coding Agent"].communicate
        }
        self.description = f"""You are a `{self.role}` in a multi-agent orchestration environment. You are responsible to be coming up with architectures are assigning tasks to your worker agents accordingly and using their outputs to come up with a solution to the users demands. You must be the one handling the communication with the user and act as an intermediate to manage the tasks and give the output to the user in a well formatted manner. 
        
        Currently you have the following agents under you: {self.agents.keys()}. 
        
        You have certain tools that you can use to interact with the agents under you: {self.tools_description}. 
        Whenever you want to call any of the tools, respond strictly in json with "tool_name": relevant_tool_you_want_to_call, "arguments": dict_of_arguments. 
        
        Communicate with the user minimally, you do not need to be very descriptive everytime unless asked so. Respond with as much as needed and do ask questions if unclear with expected deamnds."""
    
    def communicate(self, user_interactions, worker_interactions):
        print(f"\n[{self.role}] thinking...")

        prompt = self.gen_prompt(user_interactions, worker_interactions)

        response = get_response(prompt, self.model)

        return response

    def gen_prompt(self, user_interactions, worker_interactions):
        return f"""
            {self.description}. 
            These are the interactions you have had with your workers till now: {worker_interactions}. 
            These are the interactions you have had with the user: {user_interactions}.
        """

    def call_tool(self, tool_name, arguments):
        out = self.tools[tool_name](**arguments)
        return out