from tools.tool_set import ToolSet

class ToolRegistry:
    def __init__(self):
        self.tools = {}
        self.tools_description = {
            "enquire": {
                "params": {
                    "message": "Question you want to ask or clarify"
                },
                "output": ""
            },
            "final_response": {
                "params": {
                    "message": "The final result to be sent"
                },
                "output": ""
            }
        }
        self.tool_set = ToolSet()

    def register(self, tools):
        for tool_name in tools:
            self.tools[tool_name], self.tools_description[tool_name] = self.tool_set.get_func(tool_name)

    def execute(self, tool_name, arguments):
        if tool_name not in self.tools:
            return f"Unknown tool name {tool_name}"
    
        try:
            return self.tools[tool_name](**arguments)
        except Exception as e:
            return e