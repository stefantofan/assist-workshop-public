o# ASSIST Workshop — LangGraph Agent

A minimal chat interface connected to a FastAPI SSE backend, ready to plug in a LangGraph agent.

---

## Setup

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate the virtual environment

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows (PowerShell)**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows (CMD)**

```cmd
.venv\Scripts\activate.bat
```

You should see `(.venv)` at the start of your terminal prompt.

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Open `.env` and add your API key:

```
OPENAI_API_KEY=sk-...
```

### 5. Start the server

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`.

### 6. Open the frontend

Open `index.html` directly in your browser (double-click the file, or drag it into a browser tab). No extra server needed.

---

## Project structure

```
.
├── index.html      # Chat frontend (self-contained, no build step)
├── main.py         # FastAPI backend with SSE streaming
├── requirements.txt
├── .env.example    # Copy to .env and fill in your API keys
└── README.md
```

docker compose up -d
to start the search engine
