from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.models.engine import get_db
from app.models.database import ChatSession


session_router = APIRouter(prefix="/chat-sessions")

@session_router.post("/")
def get_session(session: Session = Depends(get_db)):
    new_session = ChatSession()
    session.add(new_session)
    session.commit()
    session.refresh(new_session)
    # return {"session_id": new_session.id}
    return new_session
