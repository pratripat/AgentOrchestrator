import json
import os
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

    def save_toolcall(self, usr_req, tool_name, role, params):
        if not os.path.exists("toolcall.json"):
            with open("toolcall.json", "w") as f:
                json.dump({}, f)

        with open("toolcall.json", "r+") as f:
            try: 
                data = json.load(f)
            except json.JSONDecodeError:
                data = {}

            user_entry = data.setdefault(usr_req, {})
            role_entry = user_entry.setdefault(role, {"tool_calls": []})
            
            role_entry["tool_calls"].append({
                "tool_name": tool_name,
                "params": params
            }) 

            f.seek(0)
            json.dump(data, f, indent=4)
            f.truncate()
    
    def run(self, usr_req, debug=False):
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
                    
                    if debug: self.save_toolcall(usr_req, tool_name, curr_model.role, params)

                    break
                elif (tool_name == "enquire"):
                    self.update_history(curr_model.role, params["message"])

                    if debug: self.save_toolcall(usr_req, tool_name, curr_model.role, params)

                    usr_response = input("> ")
                    self.update_history("user", usr_response)
                    
                    continue

                out = curr_model.tools.execute(tool_name, params)
                if debug: self.save_toolcall(usr_req, tool_name, curr_model.role, params)
                
                self.update_history(tool_name, out)
            except Exception as e:
                self.update_history('ERROR', e)
