import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

if not os.getenv('GEMINI_API_KEY'):
    raise RuntimeError('Add Gemini API Key to .env file')

client = genai.Client()
MODEL = 'gemini-3.8-flash'

def get_response(prompt, model=MODEL):
    response = client.models.generate_content(
        model=model,
        contents=prompt
    )

    return response.text or ""

class ManagerAgent:
    def __init__(self):
        self.role = 'Manager Agent'
        self.model = MODEL
        self.agents = []
        self.user_interactions = []
        self.worker_interactions = []
        self.description = f'''You are a `{self.role}` in a multi-agent orchestration environment. You are responsible to be coming up with architectures are assigning tasks to your worker agents accordingly and using their outputs to come up with a solution to the users demands. You must be the one handling the communication with the user and act as an intermediate to manage the tasks and give the output to the user in a well formatted manner. Currently there are no workers under you, so you must be coming with the solution temporarily yourself, until you are assigned them.'''
    
    def communicate(self, user_req):
        self.user_interactions.append(f'[User]: {user_req}')

        print(f'\n[{self.role}] thinking...')

        prompt = self.gen_prompt()

        response = get_response(prompt, self.model)

        self.user_interactions.append(f'[{self.role}]: {response}')
        
        print(response)
        
    def gen_prompt(self):
        return f'''{self.description}. These are the interactions you have had with your workers till now: {self.worker_interactions}. These are the interactions you have had with the user: {self.user_interactions}.'''

user_req = input("Welcome. What is the task for today?\n>")

ma = ManagerAgent()
ma.communicate(user_req)