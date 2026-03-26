from sqlmodel import SQLModel, Field


class ChatSession(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)