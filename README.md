
# 🏥 Pharmaceutical RAG Agent (LangChain + Groq)

An AI agent project for pharmaceutical knowledge and medical queries using **Retrieval-Augmented Generation (RAG)**, **LangChain**, and **Groq**.

---

## 💡 What it does

- Uses a document corpus of pharmaceutical / medical knowledge  
- Embeds the documents and stores them in a vector DB  
- On user query, agent retrieves relevant documents and uses an LLM to generate answers  
- Backend server to handle queries and return responses (could expose API)  

---

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+  
- API keys or credentials (if using external APIs)  
- Optionally Groq SDK or connection setup  

### Setup & Installation

```bash
git clone https://github.com/chandrasai-Durgapu/pharmaceutical-RAG-Langchain-Groq.git
cd pharmaceutical-RAG-Langchain-Groq
python -m venv venv
source venv/bin/activate   # or Windows equivalent
pip install -r requirements.txt
```
---
Copy .env.example → .env, fill necessary config values (LLM keys, vector DB etc.)
---
## Running the Server / Agent
```bash
python server/main.py
```
Or run in notebook for experimentation:
```bash
jupyter notebook trails.ipynb
```
---
## How it Works (High Level)

Document ingestion / embedding: documents in data/ get embedded and indexed

Query handling: on query, agent retrieves top documents

RAG + LLM reasoning: generate answer based on retrieved context + query

API / server: serve responses through an API

---
## Future Enhancements

Add a UI frontend (Streamlit, React)

Add web search tool to supplement knowledge base

Add caching, fallback, error handling

Deploy with CI/CD (e.g. GitHub Actions + AWS / Render)

Add tests and validation





 
