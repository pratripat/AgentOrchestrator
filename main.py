import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

if not os.getenv("GEMINI_API_KEY"):
    raise RuntimeError("Add Gemini API Key to .env file")

client = genai.Client()
MODEL = "gemini-3.1-flash-lite"

def get_response(prompt, model=MODEL):
    response = client.models.generate_content(
        model=model,
        contents=prompt
    )

    return response.text or ""

class CodingAgent:
    def __init__(self):
        self.role = "Coding Agent"
        self.model = MODEL
        self.description = f"""
            You are a `{self.role}` in a multi-agent orchestration environment. You will be working under `Manager Agent` who will be assigning you tasks and relevant information necessary for coming up with the relevant code. If you have any questions, you can ask it to the manager. Decide which language will satisfy the problem unless a specific language is given to you. Come up with simple code that satisfies the given problem unless asked for more.
        """
    
    def communicate(self, interactions):
        print(f"\n[{self.role}] thinking...")

        prompt = self.gen_prompt(interactions)

        response = get_response(prompt, self.model)

        return f"[{self.role}]: {response}"
    
    def gen_prompt(self, interactions):
        return f"{self.description}. These are the interactions you have had till now: {interactions}"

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

class AgentOrchestrator:
    def __init__(self):
        self.manager_agent = ManagerAgent()
        self.user_interactions = []
        self.worker_interactions = []
    
    def request_user(self, msg=None):
        return input(msg if msg else "Welcome. What is the task for today?\n>")
        
    def run(self):
        user_req = self.request_user()

        self.user_interactions.append(f"[User]: {user_req}")

        while True:
            response = self.manager_agent.communicate(self.user_interactions, self.worker_interactions)

            print(response)
            
            data = self.check_tool_call(response)
            print(data)
            if data is None:
                self.user_interactions.append(f"[Manager Agent]: {response}")
                break
            else:
                tool_name = data['tool_name']
                arguments = data['arguments']

                print(f"\n\t[Manager Agent] called tool {tool_name} with args {arguments}...")

                self.worker_interactions.append(f"[Manager Agent]: {arguments['task']}")

                arguments.pop("task")
                arguments["interactions"] = self.worker_interactions

                output = self.manager_agent.call_tool(tool_name, arguments)

                self.worker_interactions.append(output)

            print('='*40)
            print(self.user_interactions)
            print(self.worker_interactions)
            print('='*40)

    def check_tool_call(self, response):
        try: 
            data = json.loads(response)
            return data
        except (json.JSONDecodeError, KeyError, TypeError) as e:
            print(e)

if __name__ == '__main__':
    ao = AgentOrchestrator()
    ao.run()
    
