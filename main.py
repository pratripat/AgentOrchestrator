from core.orchestrator import AgentOrchestrator

if __name__ == "__main__":
    # prompt = "make me a chess engine that works on terminal based on the latest methods to do so"
    # prompt = "satisfy the requirements in the local req.txt file"
    # prompt = "Investigate GitHub's Copilot coding agent. Find out how it works, what tasks it can perform, and what permissions it requires. Use official documentation."
    # prompt = "make me a two player connect 4 game based on the new rules"
    # prompt = "read the connect_four.py file and add an ai to it"
    # prompt = "make me a pygame window playable version for connect_four_ai.py file"
    # prompt = "make me a basic tictactoe game"
    prompt = input("Enter prompt: ")
    ao = AgentOrchestrator()
    ao.run(prompt)