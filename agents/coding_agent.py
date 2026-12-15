from utils import *
from .base_agent import BaseAgent

class CodingAgent(BaseAgent):
    def __init__(self):
        super().__init__('Coding Agent', MODEL)

        self.setup_tools()

        self.description =  f"""
            You are a `Coding Agent` in a multi-agent orchestration environment. You will be working under `Manager Agent` who will be assigning you tasks and relevant information necessary for coming up with the relevant code. If you have any questions, you can ask it to the manager. Decide which language will satisfy the problem unless a specific language is given to you. Come up with simple code that satisfies the given problem unless asked for more. 

            The set of tools you can use are {self.tools_description}. 

            For using any of the tools, respond with valid json with `tool_name`: _ and `params`: _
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
