from pydantic import BaseModel
from typing import List, Optional

class PromptRequest(BaseModel):
    user_id: Optional[str] = None
    prompt: str
    history: Optional[List[dict]] = None

class RAGResponse(BaseModel):
    answer: str
    sources: Optional[List[str]] = None
