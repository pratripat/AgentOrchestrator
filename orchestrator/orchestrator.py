import json
from agents.coding_agent import CodingAgent

class AgentOrchestrator:
    def __init__(self):
        self.ca = CodingAgent()
        self.history = []
    
    def update_history(self, role, msg):
        self.history.append(f"[{role}]: {msg}")
        print("="*100)
        print(self.history[-1])
    
    def run(self, usr_req):
        self.update_history("user", usr_req)

        while True:
            response = self.ca.communicate(self.history)
            self.update_history(self.ca.role, response)

            try: 
                data = json.loads(response)
                tool_name = data["tool_name"]
                params = data["params"]

                if (tool_name == "final_response"):
                    self.update_history(self.ca.role, params["message"])
                    break

                out = self.ca.tools.execute(tool_name, params)
                
                self.update_history(tool_name, out)
            except Exception as e:
                print("not json lmao:", e)
