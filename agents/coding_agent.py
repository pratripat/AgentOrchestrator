from utils import *
from .base_agent import BaseAgent

class CodingAgent(BaseAgent):
    def __init__(self):
        super().__init__('Coding Agent', MODEL)

        self.setup_tools()
        self.setup_description()

    def setup_description(self):
        self.description = f"""
You are a `Coding Agent` working under a `Manager Agent` in a multi-agent environment.
Your responsibility is to come up with efficient and simple code in whatever coding language that suites the given problem to you by the Manager Agent, unless the details have been specified to you.

You have the followings set of tools {self.tools_description}

At the end, make sure to save the relevant code in a file and report to the manager agent based on what work you did.

For communicating or using any tools, respond with valid json with {{
    "sender": "{self.role}",
    "recipient": (tool name or the manager agent)
    "content": (params of the tool),
    "interaction_type": Choose one from {INTERACTION_TYPES},
}}
"""

    def setup_tools(self):
        self.tools.register("read_file", self.read_file)
        self.tools.register("write_file", self.write_file)

        self.tools_description["read_file"] = {
            "params": {
                "filename": "Filename to be read"
            },
            "output": "The content of the file or the error while reading it"
        }

        self.tools_description["write_file"] = {
            "params": {
                "filename": "Filename in which content has to be written",
                "content": "The actual content that will be written in this file"
            },
            "output": "Whether the content was written successfully or not"
        }
    
    # Can read the content of a file from the output folder 
    def read_file(self, filename):
        try: 
            with open(f"{OUTPUT_FOLDER}/{filename}", "r") as f:
                content = f.read()
                f.close()
                return content
        except Exception as e:
            return e
    
    # Write some content in a file in the output folder
    def write_file(self, filename, content):
        try:
            with open(f"{OUTPUT_FOLDER}/{filename}", "w") as f:
                f.write(content)
                f.close()
                return f"Saved {content} in the file {filename}"
        except Exception as e:
            return e
