# Local Markdown RAG & Evaluation Pipeline

A lightweight, dependency-minimal Retrieval-Augmented Generation (RAG) and automated evaluation harness built in Python using NumPy and the Google GenAI SDK (`google-genai`).

Designed to demonstrate transparent vector retrieval, strict schema-enforced structured outputs, and automated hallucination testing without heavy framework abstractions.

## Key Features

- **Zero-Framework Retrieval:** Implements paragraph-level Markdown chunking and exact cosine similarity search directly in `numpy`—keeping the retrieval math transparent and inspectable.
- **Schema-Enforced Grounding:** Uses Pydantic (`AnswerSchema`) with Gemini Structured Outputs (`gemini-3.5-flash-lite`) to guarantee deterministic JSON responses containing the answer, source filename citation, and a boolean grounding flag (`is_supported_by_context`).
- **Automated Evaluation Suite (`eval.py`):** Benchmarks end-to-end pipeline accuracy, source citation precision, latency, and out-of-scope hallucination resistance against both factual and unanswerable "trap" queries.

## Architecture

```text
docs/*.md ──▶ load_and_chunk() ──▶ embed_texts() [gemini-embedding-001]
                                         │
                                         ▼
query ──▶ embed_texts() ──▶ cosine_similarity (top-k=3) ──▶ ask() [gemini-3.5-flash-lite]
                                                                 │
                                                                 ▼
                                                 AnswerSchema (JSON + Citation)
```

## Project Structure

```text
├── docs/
│   ├── api_limits.md          # Sample rate limits & webhook retry policy
│   ├── authentication.md      # Sample token rotation & OAuth rules
│   └── deployment_policy.md   # Sample canary rollout & rollback thresholds
├── eval.py                    # 10-case benchmark suite (7 in-domain, 3 out-of-scope)
├── rag.py                     # Core chunking, embedding, retrieval, and generation logic
├── requirements.txt           # Pinned Python dependencies
└── .env.example               # Template for required environment variables
```

## Quickstart

### Prerequisites

- **Python 3.11+**
- A free Gemini API key from [Google AI Studio](https://aistudio.google.com/)

### Setup & Run

1. **Clone the repository and create a virtual environment:**

   ```bash
   git clone https://github.com/qqueue011235-wq/RAG-Evaluation-Pipeline
   cd <your-repo-name>
   python -m venv .venv
   # Windows: .venv\Scripts\activate | macOS/Linux: source .venv/bin/activate
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your API key:**

   ```bash
   cp .env.example .env
   # Add your key to .env: GEMINI_API_KEY="your-api-key-here"
   ```

4. **Run the evaluation benchmark:**
   ```bash
   python eval.py
   ```

## Evaluation Results

Tested across 10 benchmark queries (7 factual questions grounded in `docs/` + 3 out-of-scope trap questions):

- **End-to-End Accuracy:** `10/10 (100%)`
- **Source Citation Match:** `7/7 (100%)` on supported queries
- **Hallucination Resistance:** `3/3 (100%)` refusal rate (`is_supported_by_context=False`, `source_file="NONE"`) on unanswerable queries
- **Average Latency:** `~0.62s` per query

## Development Notes

- **Architecture & Evaluation:** Designed the chunking strategy, cosine retrieval pipeline, Pydantic schema constraints, and 10-case hallucination evaluation suite.
- **AI Tooling:** Used an AI coding assistant for boilerplate scaffolding, SDK migration troubleshooting, and documentation formatting; all code and evaluation outputs were reviewed and verified locally.
