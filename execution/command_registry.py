class CommandRegistry:
    def __init__(self):
        self.commands = {
            "run_python": {
                "image": "orchestrator-python:1.0",
                "executable": "python",
                "timeout": 30
            },
            "run_pytest": {
                "image": "orchestrator-python:1.0",
                "executable": "python",
                "timeout": 60
            }
        }

    def get_command(self, command_name):
        if command_name not in self.commands:
            raise ValueError(f"Unknown command: {command_name}")

        return self.commands[command_name]