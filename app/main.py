from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference
from app.modules.session.session import session_router
from app.modules.chat.router import chat_router


app = FastAPI()
app.include_router(session_router)
app.include_router(chat_router)


@app.get("/scalar-docs")
def get_scalar_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url
    )