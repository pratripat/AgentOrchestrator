from .interaction import Interaction
from uuid import uuid4

class InteractionManager:
    def __init__(self):
        self.interactions = []

    def add_interaction(self, sender, recipient, interaction_type, content):
        interaction = Interaction(
            id=str(uuid4()),
            interaction_type=interaction_type,
            sender=sender,
            content=content,
            recipient=recipient
        )
        self.interactions.append(interaction)
    
    def get_model_context(self, agent):
        context = []
        for interaction in self.interactions:
            if interaction.sender == agent or interaction.recipient == agent:
                context.append(f"{interaction.sender}->{interaction.recipient}:{interaction.content}")
        return context

    def get_last_interaction(self):
        return self.interactions[-1]