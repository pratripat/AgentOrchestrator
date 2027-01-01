import json
from agents.coding_agent import CodingAgent
from agents.research_agent import ResearchAgent
from agents.manager_agent import ManagerAgent
from agents.testing_agent import TestingAgent

from .interaction_manager import InteractionManager

from utils import ENQUIRY, FINAL_RESPONSE, TOOL_CALL, USR_REQ, TOOL_RESPONSE, AGENT_CALL

class AgentOrchestrator:
    def __init__(self):
        self.ca = CodingAgent()
        self.ra = ResearchAgent()
        self.ma = ManagerAgent()
        self.ta = TestingAgent()

        self.models = {
            "Manager Agent": self.ma,
            "Research Agent": self.ra,
            "Coding Agent": self.ca,
            "Testing Agent": self.ta
        }
        
        self.interaction_manager = InteractionManager()
        
        self.curr_model = self.ma
    
    def update_history(self, sender, recipient, interaction_type, content):
        self.interaction_manager.add_interaction(sender, recipient, interaction_type, content)
        
        print("="*100)
        # print(f"[`{sender}` -> `{recipient}`]: \n{content}")
        # print("="*100)

    def save_toolcall(self, usr_req, tool_name, role, params):
        # Refreshing the toolcall.json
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
    
    def handle_tool_call(self, sender, recipient, content):
        print(f"[{recipient}]: executing...")

        out = self.curr_model.tools.execute(recipient, content)

        self.update_history(recipient, sender, TOOL_RESPONSE, out)

        return False

    def handle_agent_call(self, sender, recipient, content):
        self.curr_model = self.models[recipient]

        return False
    
    def handle_final_response(self, sender, recipient, content):
        print("="*100)
        print(f"[{sender} -> {recipient}]: {content}")
        
        if recipient == "user": return True
        
        self.curr_model = self.models[recipient]
        return False
    
    def handle_enquiry(self, sender, recipient, content):        
        print("="*100)
        print(f"[{sender} -> {recipient}]: {content}")

        if recipient == "user": return True

        self.curr_model = self.models[recipient]
        return False
    
    def handle_response(self, response):
        try:
            print(response)

            data = json.loads(response)

            interaction_type = data["interaction_type"]
            sender = data["sender"]
            content = data["content"]
            recipient = data["recipient"]

            self.update_history(sender, recipient, interaction_type, content)
            
            if interaction_type == TOOL_CALL: 
                return self.handle_tool_call(sender, recipient, content)
            elif interaction_type == AGENT_CALL:
                return self.handle_agent_call(sender, recipient, content)
            elif interaction_type == ENQUIRY: 
                return self.handle_enquiry(sender, recipient, content)
            elif interaction_type == FINAL_RESPONSE:
                return self.handle_final_response(sender, recipient, content)

        except Exception as e:
            return f"[ERROR]: {e}"
    
    def run(self, usr_req, debug=False):
        self.update_history("user", self.curr_model.role, USR_REQ, usr_req)
        
        while True:
            context = self.interaction_manager.get_model_context(self.curr_model.role)

            response = self.curr_model.communicate(context)

            action = self.handle_response(response)

            if action: break
