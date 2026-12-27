from typing import Literal
from pydantic import BaseModel


class Message(BaseModel):
    role: Literal["user", "system", "assistant", "tool"]  # restrict allowed roles
    content: str  # restrict content to strings
    tool_call_id: str | None = None  # optional tool call id
