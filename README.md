# RAG Financial Reports Analyzer

**Built a Retrieval-Augmented Generation (RAG) system for analyzing SBP financial reports.**

Built an asynchronous Retrieval-Augmented Generation (RAG) system using FastAPI, Redis Queue (RQ), and Qdrant. The system performs background query processing, vector similarity search, and OpenAI-powered answer generation with job polling and fault tolerance.
This RAG model can read unstructured data and extract key insights, going beyond traditional structured data analysis with Excel, Python, or SQL. It represents next-generation analytics, enabling companies with large amounts of unstructured information to gain actionable intelligence efficiently.

---

## Features

- Async query processing using **FastAPI + Redis Queue (RQ)**
- PDF chunking and vector embeddings via **OpenAIEmbeddings**
- Semantic search using **Qdrant vector store**
- LLM-powered insights using **OpenAI GPT-5**
- Interactive UI via **Streamlit** for analysts
- Page-level references from PDF chunks
- Designed for unstructured financial reports

---

## Architecture

User → Streamlit UI → FastAPI endpoints → RQ Worker → Qdrant → OpenAI → Result

## Installation

```bash
# Clone repo
git clone https://github.com/<your-username>/rag-financial-reports-analyzer.git
cd rag-financial-reports-analyzer

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
```
# Running the Project

## Start FastAPI

python main.py

## Start RQ worker

rq worker default --worker-class rq.worker.SimpleWorker

## Run Streamlit UI

streamlit run streamlit_app.py

## Example Queries

"Summarize key monetary policy decisions in 2025 report."

"Extract GDP growth, inflation rate, and interest rates with page numbers."

"Identify main risks to banking sector stability."

## Skills Demonstrated

Python backend development: FastAPI, RQ

Vector databases: Qdrant

LLM integration: OpenAI GPT-5 embeddings and completions

Data analysis: Extracting KPIs & trends from unstructured PDFs

Frontend / dashboard: Streamlit interactive UI

Asynchronous processing: Background jobs with Redis queue

#Notes

Replace .env values with your own OpenAI API key and Redis credentials

The repository uses sample PDFs for demonstration

OPENAI_API_KEY=your_openai_api_key

REDIS_HOST=localhost

REDIS_PORT=6379

QDRANT_URL=http://localhost:6333

## 4️⃣ `.gitignore`

## gitignore

# Python

__pycache__/

*.pyc

*.pyo

*.pyd

.env

.venv/

*.sqlite3

# Streamlit / temporary

.streamlit/

# VSCode

.vscode/

requirements.txt

fastapi

uvicorn

python-dotenv

openai

langchain

langchain-openai

langchain-qdrant

qdrant-client

redis

rq

streamlit

pandas

<img width="974" height="602" alt="image" src="https://github.com/user-attachments/assets/66e084c2-b9eb-4118-b235-8f8f9a5a5bd4" />

🧠 Skills & Tools

## Programming & Backend

Python

FastAPI

Redis Queue (RQ)

## Asynchronous job processing

AI / LLM & RAG

Retrieval-Augmented Generation (RAG)

OpenAI API (LLM + Embeddings)

Vector similarity search

Prompt engineering

Unstructured data processing

## Data & Analytics

Unstructured data analysis (PDFs, reports)

Feature extraction from text

Insight generation for financial and economic documents

Context-based question answering

## Vector Databases

Qdrant

Embedding-based retrieval

Semantic search

## Frontend / UI

Streamlit (interactive UI for querying & job tracking)

## Dev & Infrastructure

Redis

Environment variable management (.env)

Git & GitHub
REST APIs
