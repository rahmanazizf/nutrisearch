from app.core.setting import setting
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from app.modules.chat.schema import ChatRequest
from fastapi import Depends
from sqlmodel import Session
from app.models.engine import get_db
from app.models.database import ChatSession
from agents import Agent, Runner, set_tracing_disabled, RawResponsesStreamEvent, RunItemStreamEvent
from agents.extensions.memory import SQLAlchemySession
from openai.types.responses import ResponseFunctionToolCall, ResponseTextDeltaEvent
from app.modules.agents.models import llm_model
from app.modules.agents.tools import search_web, hitung_kalori
from app.modules.agents.prompt import SYSTEM_PROMPT
from app.models.engine import engine
from app.core.setting import setting
import asyncio
import json


chat_router = APIRouter(prefix="/chat", tags=["Chat"])

@chat_router.post("/")
async def generate_answer(request: ChatRequest, db: Session = Depends(get_db)):

    session = SQLAlchemySession(
        session_id=request.session_id,
        engine=engine,
        create_tables=True,
    )

    agent = Agent(name="Assistant", instructions=SYSTEM_PROMPT, model=llm_model, tools=[search_web, hitung_kalori])
    runner = Runner.run_streamed(
        starting_agent=agent,
        input=request.message,
        session=session,
        )
    async def stream():
        async for event in runner.stream_events():
            if event.type == 'raw_response_event' and isinstance(event, RawResponsesStreamEvent):
                if isinstance(event.data, ResponseTextDeltaEvent) and event.data.delta != "":
                    yield f"data: {json.dumps({'type': 'text_delta', 'delta': event.data.delta})}\n\n"
            elif isinstance(event, RunItemStreamEvent) and event.name == 'tool_called' :
                if isinstance(event.item.raw_item, ResponseFunctionToolCall):
                    yield f"data: {json.dumps({'type': 'tool_call', 'name': event.item.raw_item.name, 'arguments': event.item.raw_item.arguments})}\n\n"
    return StreamingResponse(stream(), media_type="text/event-stream")
   