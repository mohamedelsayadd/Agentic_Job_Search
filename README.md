# Agentic Job Search

AI-powered job search automation using LLM agents and LangGraph.

## Overview

Agentic Job Search is an intelligent job hunting system that uses Large Language Model agents to find and summarize job opportunities. It accepts natural language queries, optimizes them, searches major job sites (LinkedIn, Indeed, Glassdoor), scrapes detailed information, and presents formatted results.

## Architecture

The system uses a LangGraph StateGraph with 4 sequential agents:

```
[Query Optimization] → [Search (Tavily)] → [Scrape (ScrapeGraph)] → [Format Output]
```

- **QueryOptimizerAgent**: Converts natural language to optimized search queries
- **search_tool**: Executes web search via Tavily API
- **scrape_tool**: Extracts job details using ScrapeGraph AI
- **FormatterAgent**: Presents results in readable format

## Tech Stack

| Component | Technology |
|-----------|------------|
| Web Framework | FastAPI, Uvicorn |
| AI Agents | LangChain, LangGraph, LangChain-OpenAI, LangChain-Ollama |
| Web Scraping | ScrapeGraph AI, Scrapling |
| Search | Tavily API |
| Task Queue | Celery |
| Message Broker | RabbitMQ |
| Cache | Redis |
| Monitoring | Flower |

## Project Structure

```
├── src/
│   ├── main.py                    # FastAPI entry point
│   ├── routes.py                  # API endpoints
│   ├── celery_app.py              # Celery worker config
│   ├── Search.py                  # Tavily search wrapper
│   ├── Agents/                    # LangGraph agent system
│   │   ├── workflow.py            # Workflow orchestrator
│   │   ├── state.py               # AgentState definitions
│   │   ├── JobSearchAgent/        # Search & scrape tools
│   │   ├── QueryOptimizerAgent/  # Query optimization
│   │   └── FormatterAgent/        # Results formatter
│   ├── services/                  # Provider abstraction layer
│   │   ├── LLMService/           # OpenAI, Ollama
│   │   ├── SearchService/        # Tavily
│   │   └── ScrapeService/        # ScrapeGraph
│   └── tasks/                    # Celery background tasks
├── docker/                        # Docker Compose for RabbitMQ & Redis
├── simple_agent.py               # Simple agent demo
└── test.py                       # Workflow tests
```

## Setup

### 1. Install Dependencies

```bash
uv sync
```

### 2. Configure Environment

```bash
cp src/.env.example src/.env
```

Edit `src/.env` with your API keys:

```env
TAVILY_API_KEY=your-tavily-api-key
OPENAI_API_KEY=your-openai-api-key
MODEL_PROVIDER=openai
```

### 3. Start Infrastructure

```bash
cd docker && docker-compose up -d
```

### 4. Run Application

```bash
# API Server
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# Celery Worker (separate terminal)
celery -A src.celery_app worker --loglevel=info

# Flower Monitoring (optional)
celery -A src.celery_app flower --conf=src.flower_config.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/jobs/search` | Submit job search query |
| GET | `/api/v1/jobs/query/{task_id}` | Get results by task ID |

### Example Request

```bash
curl -X POST http://localhost:8000/api/v1/jobs/search \
  -H "Content-Type: application/json" \
  -d '{"content": "Senior AI Engineer in Germany, remote"}'
```

## Configuration Options

```env
# LLM
MODEL_PROVIDER=openai              # or "ollama"
OPENAI_MODEL=gpt-4o
OPENAI_TEMPERATURE=0.0

# Ollama (if using)
OLLAMA_MODEL=gpt-oss:120b-cloud
OLLAMA_BASE_URL=http://localhost:11434

# Services
SEARCH_PROVIDER=tavily
SCRAPE_PROVIDER=scrapegraph

# Celery
CELERY_BROKER_URL=amqp://user:pass@localhost:5672/vhost
CELERY_RESULT_BACKEND=redis://:1234@localhost:6379/0
```

## Requirements

- Python 3.12+
- Docker & Docker Compose
- Tavily API key
- OpenAI API key (or Ollama for local models)
