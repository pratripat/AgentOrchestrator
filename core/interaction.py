from dataclasses import dataclass, field
from datetime import datetime
from typing import Any
from uuid import uuid4

@dataclass
class Interaction:
    id: str
    interaction_type: str
    sender: str
    content: Any
    recipient: str | None = None
    timestamp: datetime = field(default_factory=datetime.now)