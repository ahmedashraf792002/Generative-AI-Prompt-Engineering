# Ticket Triage — AI Support Ticket Summarizer

**Capstone project #2 — Week 6, Generative AI & Prompt Engineering, NeuroFive Solutions**

Paste a messy support ticket — a whole email thread, greeting and signature
included — and get back a clean triage: one-sentence summary, category,
urgency, extracted key details, and a suggested reply grounded in your
actual company policies (not invented ones).

---

## The Problem

Support agents lose time re-reading long, rambling tickets just to figure
out what the customer actually needs before they can even start drafting a
reply. And when an AI *does* draft a reply, the real risk isn't bad
grammar — it's confidently stating a wrong policy (wrong refund window,
wrong cancellation terms) that the customer then screenshots. This tool
solves both: fast triage, and replies that only state policy details that
are actually retrieved from a real knowledge base.

## Approach

This one chains two AI calls around a retrieval step, instead of a single
prompt — a small pipeline:

1. **Extract (Week 5 — structured JSON output):** the raw ticket text is
   sent to the model with instructions to return one exact JSON schema
   (`summary`, `category`, `urgency`, `customer_name`, `customer_email`,
   `key_details`), validated server-side.
2. **Retrieve (Week 3 — RAG):** the extracted summary is embedded and
   compared via cosine similarity against a small knowledge base of 5
   company policies (refund, shipping, account/password, cancellation,
   warranty). Articles below a similarity threshold are dropped — if
   nothing relevant is found, the app knows it.
3. **Draft, grounded:** a second prompt asks the model to write a reply
   using *only* the retrieved policy text. If nothing was retrieved, the
   prompt explicitly tells it not to invent a policy and instead write a
   reply that escalates to a human agent.

This mirrors a real internal tool a support team would actually use, and
demonstrates the two "advanced element" options from the task at once
(structured output *and* RAG) rather than picking just one.

**History + Dashboard:** every triaged ticket is saved to a local SQLite
database (`history.py`), and a `/dashboard` page shows aggregate stats -
total tickets, grounded-vs-escalated rate, and breakdowns by category and
urgency as simple bar charts - plus a recent-tickets table. This turns the
app from a single-ticket demo into something closer to what a real support
team lead would actually want to glance at.

## Tech Stack

- **Backend:** Python + Flask
- **AI generation:** Ollama running `qwen2.5:7b` locally
- **Retrieval:** `sentence-transformers` (`all-MiniLM-L6-v2`) + NumPy
  cosine similarity — a small in-memory KB, no vector database needed at
  this scale
- **Frontend:** plain HTML/CSS/JS, no framework
- **Design:** a helpdesk-ticket visual metaphor — a "ticket stub" (like a
  boarding pass) for the summary/category/urgency, and a clear grounded-vs-
  escalated banner so it's visually obvious whether the reply is backed by
  real policy or not

## Running It

```bash
git clone <your-repo-url>
cd ticket-summarizer
pip install -r requirements.txt

ollama pull qwen2.5:7b
ollama serve                # if not already running

python app.py
```

Open `http://localhost:5000`, paste a ticket, hit **Triage this ticket**.

## Testing

`sample_test_inputs.md` has 5 realistic tickets: a refund request, a late
shipment, a locked-out account, a vague app-crash complaint, and a
cancellation question. Four of the five should ground in a real KB policy;
the app-crash one deliberately has no matching policy in this small KB, to
verify the escalation path works instead of the model inventing a
technical-support policy that doesn't exist.

Also verified independently before relying on any live model:
- The retrieval function's ranking and similarity-threshold logic (tested
  with a lightweight mock embedder, since real embedding downloads need
  internet access not available in every environment)
- The full 3-step pipeline end-to-end against the real Flask endpoint for
  both the grounded path and the escalation path, using realistic mocked
  model outputs for all 5 sample tickets
- Structural checks confirming every HTML id referenced in the JS actually
  exists, and the CSS has no unbalanced rules

## What I'd Improve With More Time

- **Bigger, real knowledge base** — 5 policies is a demo-sized stand-in;
  a real deployment would index actual help-center articles and probably
  need proper chunking (like the Week 3 RAG project) instead of one
  embedding per whole article
- **Multi-ticket batch mode** — paste a CSV of tickets, get a triage table
  back, closer to how a real support queue would use this
- **Feedback loop** — let the agent edit the reply before sending, and log
  those edits to eventually fine-tune the reply-drafting prompt
- **Confidence display for the extraction step**, not just the retrieval
  step — right now urgency/category are trusted as-is from the model with
  no confidence signal shown to the agent
- **Automation trigger (Week 4 skill)** — wiring this to actually pull
  from a live ticket queue (e.g. a Zendesk/Gmail webhook) instead of
  copy-paste input, closing the loop with the Week 5 automation task

## Project Structure

```
ticket-summarizer/
├── app.py                  # Flask backend: extract -> retrieve -> draft pipeline
├── knowledge_base.py       # KB articles + embedding-based retrieval
├── history.py              # SQLite persistence for triaged tickets
├── templates/
│   ├── index.html          # main triage page
│   └── dashboard.html      # analytics dashboard page
├── static/
│   ├── style.css           # helpdesk ticket-stub visual design
│   ├── dashboard.css       # dashboard-specific styles (stat cards, bar charts)
│   ├── app.js               # fetch call + result rendering
│   └── dashboard.js         # fetches /api/stats + /api/history, renders charts
├── sample_test_inputs.md   # 5 test tickets (grounded + escalation cases)
├── requirements.txt
└── README.md
```
