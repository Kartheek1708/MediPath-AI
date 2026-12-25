from pydantic import BaseModel, Field


# Schema for receiving chat questions
class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        max_length=1000,
        description="User's medical question"
    )
 
# Schema for document citations
class ChatSource(BaseModel):

    chunk_id: int
    document_name: str
    page_number: int
    score: float

# Schema for sending chat responses
class ChatResponse(BaseModel):

    success: bool
    answer: str
    sources: list[ChatSource] = Field(default_factory=list) 