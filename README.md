# 🚀 Enterprise RAG System

An **Enterprise-grade Retrieval-Augmented Generation (RAG)** application designed for scalable, secure, and production-ready AI solutions. This project integrates modern LLM engineering practices including vector search, observability, LLM security, evaluation, and guardrails to deliver reliable responses from enterprise documents.

---

## ✨ Features

- 📄 Intelligent PDF Document Ingestion
- 🔍 Semantic Search using Vector Embeddings
- 🧠 Retrieval-Augmented Generation (RAG)
- 🛡️ LLM Guardrails for Safe Responses
- 🔐 Security Layer for Prompt Injection Protection
- 📊 End-to-End Observability using Logfire
- 🚀 FastAPI Backend
- 🎨 Interactive Streamlit Interface
- 📈 RAG Evaluation using RAGAS
- ⚡ Multi-LLM Support (Gemini, OpenAI, Groq)

---

# 🏗️ System Architecture

```
                     User Query
                         │
                         ▼
                  Streamlit UI
                         │
                         ▼
                    FastAPI Server
                         │
      ┌──────────────────┼──────────────────┐
      │                  │                  │
      ▼                  ▼                  ▼
 Security Check     Guardrails AI      Query Logging
      │                  │                  │
      └──────────────┬───┴──────────────────┘
                     ▼
               Retrieval Engine
                     │
             Vector Database (Qdrant)
                     │
              Similarity Search
                     │
                     ▼
              Relevant Chunks
                     │
                     ▼
                Gemini / OpenAI
                     │
                     ▼
              Generated Response
                     │
                     ▼
                 Streamlit UI
```

---

# 📂 Project Structure

```
Enterprise-RAG/
│
├── app.py                         # Streamlit UI
├── main.py                        # FastAPI Entry Point
├── requirements.txt
├── README.md
│
├── config/
│   ├── settings.py
│   └── constants.py
│
├── ingestion/
│   ├── pdf_loader.py
│   ├── text_splitter.py
│   ├── document_parser.py
│   └── ingestion_pipeline.py
│
├── embeddings/
│   ├── embedding_model.py
│   ├── vector_store.py
│   └── qdrant_client.py
│
├── retrieval/
│   ├── retriever.py
│   ├── hybrid_search.py
│   └── reranker.py
│
├── llm/
│   ├── gemini.py
│   ├── openai.py
│   ├── prompt_template.py
│   └── response_generator.py
│
├── guardrails/
│   ├── output_guard.py
│   ├── input_guard.py
│   └── validators.py
│
├── security/
│   ├── prompt_injection.py
│   ├── pii_detection.py
│   ├── toxicity_filter.py
│   └── security_pipeline.py
│
├── observability/
│   ├── logfire.py
│   ├── tracing.py
│   └── monitoring.py
│
├── evaluation/
│   ├── ragas_eval.py
│   ├── metrics.py
│   └── benchmark.py
│
├── api/
│   ├── routes.py
│   └── schemas.py
│
├── utils/
│   ├── helpers.py
│   ├── logger.py
│   └── file_utils.py
│
├── uploads/
│
├── data/
│
└── tests/
```

---

# ⚙️ Tech Stack

| Category | Technologies |
|-----------|--------------|
| Language | Python |
| Backend | FastAPI |
| Frontend | Streamlit |
| Framework | LangChain |
| LLM | Gemini / OpenAI / Groq |
| Vector Database | Qdrant |
| Embeddings | Gemini Embeddings |
| Security | Guardrails AI |
| Gateway | Portkey AI |
| Observability | Logfire |
| Evaluation | RAGAS |
| Deployment | Docker |

---

# 📖 Pipeline

### 1️⃣ Document Ingestion

- Upload PDF documents
- Parse text
- Chunk documents
- Store metadata

---

### 2️⃣ Embedding Generation

- Generate semantic embeddings
- Store vectors inside Qdrant
- Metadata indexing

---

### 3️⃣ Retrieval

- Semantic Similarity Search
- Retrieve Top-K documents
- Context preparation

---

### 4️⃣ Security Layer

Before reaching the LLM, every query passes through:

- Prompt Injection Detection
- Jailbreak Detection
- Toxic Content Filtering
- PII Detection
- Input Validation

---

### 5️⃣ Guardrails

After generation:

- Output Validation
- Hallucination Reduction
- Response Formatting
- JSON Validation
- Safe Response Enforcement

---

### 6️⃣ Response Generation

The retrieved context is combined with the user query and passed to the LLM to generate grounded responses.

---

### 7️⃣ Observability

Every request logs:

- Latency
- Tokens Used
- Retrieved Documents
- LLM Response
- Errors
- Cost Analysis

using **Logfire**.

---

### 8️⃣ Evaluation

The RAG pipeline is continuously evaluated using:

- Faithfulness
- Context Precision
- Context Recall
- Answer Relevancy

via **RAGAS**.

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/<username>/Enterprise-RAG.git
```

Navigate to the project

```bash
cd Enterprise-RAG
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run FastAPI

```bash
uvicorn main:app --reload
```

Run Streamlit

```bash
streamlit run app.py
```

---

# 📸 User Workflow

1. Upload PDF
2. Documents are ingested
3. Chunks are embedded
4. Stored inside Qdrant
5. User asks a question
6. Similar documents are retrieved
7. Security checks validate input
8. Guardrails validate output
9. LLM generates response
10. Logs are captured
11. Evaluation metrics are recorded

---

# 🔒 Security Features

- Prompt Injection Detection
- Jailbreak Prevention
- PII Masking
- Toxicity Detection
- Secure Prompt Templates
- Output Validation
- Hallucination Mitigation

---

# 📊 Evaluation Metrics

- Faithfulness
- Answer Relevancy
- Context Precision
- Context Recall
- Latency
- Token Usage
- Cost Monitoring

---

# 🎯 Future Improvements

- Hybrid Search (BM25 + Vector Search)
- Multi-Document Conversations
- Citation Generation
- Role-Based Access Control (RBAC)
- Authentication (JWT/OAuth)
- Redis Caching
- Multi-modal RAG
- Kubernetes Deployment
- CI/CD Pipeline
- Multi-Agent Support

---

# 👨‍💻 Author

**Yash Singh**

Generative AI Engineer | AI/ML Engineer

- LinkedIn: https://linkedin.com/in/yash-singh
- GitHub: https://github.com/Mrhacker6

---

# ⭐ If you found this project useful, don't forget to star the repository!
