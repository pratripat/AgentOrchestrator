import json
from agents.coding_agent import CodingAgent
from agents.research_agent import ResearchAgent

class AgentOrchestrator:
    def __init__(self):
        self.ca = CodingAgent()
        self.ra = ResearchAgent()
        self.history = []
    
    def update_history(self, role, msg):
        self.history.append(f"[{role}]: {msg}")
        print("="*100)
        print(self.history[-1])
    
    def run(self, usr_req):
        self.update_history("user", usr_req)
        curr_model = self.ra

        while True:
            response = curr_model.communicate(self.history)
            self.update_history(curr_model.role, response)

            try: 
                data = json.loads(response)
                tool_name = data["tool_name"]
                params = data["params"]

                if (tool_name == "final_response"):
                    self.update_history(curr_model.role, params["message"])
                    break
                elif (tool_name == "enquire"):
                    self.update_history(curr_model.role, params["message"])

                    usr_response = input("> ")
                    self.update_history("user", usr_response)
                    
                    continue

                out = curr_model.tools.execute(tool_name, params)
                
                self.update_history(tool_name, out)
            except Exception as e:
                self.update_history('ERROR', e)
