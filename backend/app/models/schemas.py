from pydantic import BaseModel


class KBEntry(BaseModel):
    question: str
    answer: str


class NLPRequest(BaseModel):
    text: str
    user_id: str | None = None


class NLPResponse(BaseModel):
    reply: str
