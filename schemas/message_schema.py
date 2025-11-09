from pydantic import BaseModel, Field

class MessageInput(BaseModel):
    message: str = Field(..., max_length=500)