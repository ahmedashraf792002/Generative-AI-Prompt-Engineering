# ✨ Generative AI & Prompt Engineering

> Weekly tasks and capstone projects from the **NeuroFive Solutions Generative AI & Prompt Engineering Internship**.

## Overview

This repo collects the work from a multi-week internship: one folder per week, from basic prompting to retrieval-augmented generation (RAG), structured outputs, multi-agent pipelines, no-code automation, and a final capstone app. Each folder contains notebooks or scripts plus a short write-up of the approach.

## Contents

| Folder | What it covers |
|---|---|
| `Week1/Prompt Zero vs Few` | Zero-shot versus few-shot prompting, compared in a notebook. |
| `Week1/Resuable Prompt` | A reusable prompt template library for customer-support replies (`prompt_library_v1.md`). |
| `Week2/Circuit Chatbot` | "Circuit", an IT-helpdesk chatbot for NeuroFive built around a system prompt (script, notebook and write-up). |
| `Week2/Cot vs Plain Prompting` | Chain-of-thought and persona prompting compared with plain prompting on a business-math problem. |
| `Week3/Rag mini project` | Chat with your own document: chunking, `all-MiniLM-L6-v2` embeddings, FAISS retrieval of the top 3 chunks, answered by a local LLM through Ollama. |
| `Week3/Structured outputs` | Extracting clean JSON (name, email, issue type, urgency) from support messages. |
| `Week4/Multi Agent Writer Editor` | A two-agent chain: a Writer drafts, an Editor improves it and returns a changelog. |
| `Week5/workflow` | **Customer Feedback Auto-Triage**: a no-code n8n workflow with Groq and Google Sheets (importable JSON, with its own README). |
| `Ticket Summarizer` | **Capstone**: a Flask app that triages support tickets (see below). |

## Capstone: Ticket Triage

Paste a messy support ticket and get a one-sentence summary, category, urgency, key details and a suggested reply.

1. **Extract:** the ticket goes to the model, which returns validated JSON.
2. **Retrieve:** the summary is embedded and matched by cosine similarity against a small policy knowledge base (refund, shipping, account, cancellation, warranty). Weak matches are dropped.
3. **Draft:** the reply uses only the retrieved policy text; if nothing relevant is found, the reply escalates to a human instead of inventing a policy.
4. **History and dashboard:** every ticket is saved to SQLite and a `/dashboard` page shows totals, grounded-versus-escalated rate and breakdowns by category and urgency.

Screenshots are in `Ticket Summarizer/Images/` and the slides are in `Ticket Summarizer/docs/`. See `Ticket Summarizer/README.md` for details.

## Tech stack

Python, Flask, LangChain, Ollama (local models such as `qwen2.5:3b`), sentence-transformers, FAISS, SQLite, n8n, Groq, Jupyter

## How to run

Each week's folder is self-contained. Install what its script imports (for example `pip install langchain-ollama langchain-community faiss-cpu sentence-transformers`), start Ollama with the model named in the script, and run the notebook or script. For the capstone:

```bash
cd "Ticket Summarizer"
pip install -r requirements.txt
python app.py
```

Never commit API keys; use environment variables.

---

Made by Ahmed Ashraf.
