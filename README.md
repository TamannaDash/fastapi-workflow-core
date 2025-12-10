# Minimal Workflow Engine

A simplified graph-based workflow engine built with Python and FastAPI, inspired by LangGraph.

## Features

- **Node/Edge Architecture**: Define workflows as nodes (functions) connected by edges.
- **Shared State**: State flows between nodes as a dictionary.
- **Branching & Looping**: Support for conditional transitions and cyclic graphs.
- **Tool Registry**: Modular tool system.
- **FastAPI Interface**: Create and run graphs via REST API.

## Project Structure

- `app/engine`: Core engine logic (`Node`, `Graph`, `WorkflowRunner`).
- `app/workflows`: Sample workflows (e.g., Code Review Agent).
- `app/main.py`: FastAPI application.
- `requirements.txt`: Dependencies.

## Setup

1. **Install Dependencies**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Usage

### Run the Server
```bash
uvicorn app.main:app --reload
```
Open [http://localhost:8000/docs](http://localhost:8000/docs) to see the API Swagger UI.

### Run the Sample Workflow (Code Review)
You can run the verification script to test the logic without the server:
```bash
python test_engine.py
```

### API Endpoints

- `POST /graph/create`: Define your nodes and edges.
- `POST /graph/run`: Start a workflow run.
- `GET /graph/state/{run_id}`: Check the progress and final state.

## Improvements (Future Work)

- **Persistence**: Use a database (SQLite/Postgres) instead of in-memory storage.
- **Async Execution**: Use Celery or asyncio for long-running tasks.
- **Advanced DSL**: Richer condition language for edges.
- **Visualizer**: Frontend to visualize the graph execution.
