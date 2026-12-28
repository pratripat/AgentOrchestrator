from core.orchestrator import AgentOrchestrator

if __name__ == "__main__":
    # prompt = "make me a research report explaining the current methods for building a chess engine in detail"
    # prompt = "satisfy the requirements in the local req.txt file"
    prompt = "Investigate Docker Compose health checks. Explain how they work and how depends_on interacts with service health conditions."
    ao = AgentOrchestrator()
    ao.run(prompt)