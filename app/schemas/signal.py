from pydantic import BaseModel, Field

class Signal(BaseModel):
    category: str = Field(description="type of Signal")
    score: float = Field(ge=0, le=10)
    confidence: float = Field(ge=0, le=1)
    reasoning: str
    

