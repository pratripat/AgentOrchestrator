class ToolRegistry:
    def __init__(self):
        self.tools = {}

    def register(self, tool_name, function):
        self.tools[tool_name] = function
    
    def execute(self, tool_name, arguments):
        if tool_name not in self.tools:
            return f"Unknown tool name {tool_name}"
    
        try:
            return self.tools[tool_name](**arguments)
        except Exception as e:
            return e