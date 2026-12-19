from orchestrator.orchestrator import AgentOrchestrator

if __name__ == "__main__":
    ao = AgentOrchestrator()

    with open("tests/reqs.txt", "r") as f:
        lines = f.readlines()

        for line in lines:
            ao.run(line, debug=True)

    # ao.run("Satisfy the requirements in the file req.txt")

