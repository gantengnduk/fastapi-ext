from pydantic import BaseModel


class NoteResponse(BaseModel):
    id: int
    title: str
    content: str


class NoteRequest(BaseModel):
    title: str
    content: str
