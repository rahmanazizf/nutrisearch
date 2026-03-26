# Nutrisearch

A FastAPI-based AI agent application for nutrition analysis with real-time streaming responses. The agent specializes in analyzing food calorie content and providing nutritional insights using web search capabilities.

## Features

- 🤖 AI-powered nutrition assistant using OpenAI models via OpenRouter
- 🔍 Web search integration with Tavily for accurate nutritional data
- 📊 Calorie calculation and analysis tools
- 💬 Real-time streaming chat responses
- 🗄️ Session-based conversations with SQLAlchemy memory
- 📡 Server-Sent Events (SSE) for streaming responses
- 🔧 Interactive API documentation with Scalar

## Tech Stack

- **Backend**: FastAPI
- **AI Agent**: OpenAI Agents framework
- **Database**: SQLite with SQLAlchemy/SQLModel
- **Search**: Tavily API
- **LLM**: Qwen 3.5 35B via OpenRouter
- **Migration**: Alembic
- **Environment**: Python 3.10+

## Prerequisites

- Python 3.10 or higher
- API keys for:
  - OpenRouter (OPENAI_API_KEY)
  - Tavily (TAVILY_API_KEY)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd agent-streaming-2
```

2. Create and activate virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file with your API keys:
```env
OPENAI_API_KEY=your_openrouter_api_key
TAVILY_API_KEY=your_tavily_api_key
DATABASE_URL=sqlite+aiosqlite:///./dev.db
```

## Database Setup

Run database migrations:
```bash
alembic upgrade head
```

## Running the Application

Start the FastAPI server:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Chat
- `POST /chat/` - Send a message to the nutrition assistant
  - Request body: `{"session_id": "string", "message": "string"}`
  - Returns: Server-Sent Events stream with text deltas and tool calls

### Session Management
- Session endpoints available via `/session/` router

### Documentation
- `GET /scalar-docs` - Interactive API documentation
- `GET /docs` - FastAPI automatic docs
- `GET /openapi.json` - OpenAPI schema

## Agent Capabilities

The nutrition assistant can:
- Search for nutritional information of foods
- Calculate calorie percentages against daily requirements
- Provide nutritional analysis and recommendations
- Maintain conversation context across sessions

## Development


### Database Migrations
- Create new migration: `alembic revision --autogenerate -m "message"`
- Apply migrations: `alembic upgrade head`

## Project Structure

```
agent-streaming-2/
├── app/
│   ├── core/
│   │   └── setting.py          # Configuration settings
│   ├── models/
│   │   ├── database.py         # Database models
│   │   ├── engine.py           # Database engine setup
│   │   └── __init__.py
│   ├── modules/
│   │   ├── agents/
│   │   │   ├── models.py       # LLM model configuration
│   │   │   ├── prompt.py       # System prompt
│   │   │   ├── tools.py        # Agent tools
│   │   │   └── __init__.py
│   │   ├── chat/
│   │   │   ├── router.py       # Chat API endpoints
│   │   │   ├── schema.py       # Request/response schemas
│   │   │   └── __init__.py
│   │   ├── session/
│   │   │   └── session.py       # Session management
│   │   └── __init__.py
│   └── main.py                 # FastAPI application
├── alembic/                    # Database migrations
├── pyproject.toml              # Project configuration
├── README.md                   # This file
└── requirements.txt            # Python dependencies
```