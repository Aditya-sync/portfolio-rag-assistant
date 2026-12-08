# Portfolio RAG Assistant

A retrieval-augmented generation (RAG) assistant that answers questions about Aditya's projects, skills, and experience using a locally maintained portfolio knowledge base.

The project retrieves relevant information from portfolio documents, passes that context to a local language model, and returns an answer with the source documents used. It is designed to power a portfolio Q&A experience for visitors and recruiters.

## How it works

The application follows a straightforward RAG pipeline:

1. **Ingest** — read Markdown (`.md`) and text (`.txt`) documents from `data/raw/`.
2. **Chunk** — split each document into overlapping text chunks so relevant passages can be retrieved independently.
3. **Embed** — generate vector embeddings using Ollama's `nomic-embed-text` model.
4. **Index** — store the embeddings and source metadata in a persistent Chroma collection.
5. **Retrieve** — embed an incoming question and retrieve the most similar chunks.
6. **Generate** — provide the retrieved context and question to Ollama's `llama3.2` model.
7. **Return** — expose the generated answer and the source filenames through a FastAPI endpoint.

```text
Portfolio documents (data/raw/)
          |
          v
    Document ingestion
          |
          v
   Recursive chunking
          |
          v
 Ollama embedding model
   (nomic-embed-text)
          |
          v
  Chroma vector database
          |
     User question
          |
          v
       Retrieval
          |
          v
 Retrieved context + prompt
          |
          v
  Ollama chat model
      (llama3.2)
          |
          v
   Answer + source files
          |
          v
       FastAPI
```

## Tech stack

| Component | Technology |
| --- | --- |
| Language | Python |
| RAG orchestration | LangChain |
| Chat model | Ollama — `llama3.2` |
| Embeddings | Ollama — `nomic-embed-text` |
| Vector store | Chroma |
| API | FastAPI |
| Request/response validation | Pydantic |
| Text splitting | LangChain RecursiveCharacterTextSplitter |

## Repository structure

```text
portfolio-rag-assistant/
├── api/
│   └── main.py              # FastAPI application and /ask endpoint
├── scripts/
│   └── build_index.py       # Build the vector index from portfolio documents
├── src/
│   ├── config.py            # Models, paths, and RAG parameters
│   ├── ingest.py            # Load .md and .txt source documents
│   ├── chunker.py           # Split documents into overlapping chunks
│   ├── embedder.py           # Ollama embedding client
│   ├── vectorstore.py       # Chroma vector store integration
│   ├── retriever.py         # Similarity search
│   ├── prompts.py           # Context-grounded system prompt
│   └── rag_chain.py         # Retrieval + LLM answer generation
├── tests/
│   └── test_retriever.py    # Retriever smoke test
├── data/
│   ├── raw/                 # Add portfolio .md and .txt files here (local)
│   └── processed/           # Generated/processed data (local)
├── chroma_db/               # Persistent Chroma index (local)
├── requirements.txt
└── README.md
```

The `data/raw/` and `chroma_db/` directories are local runtime data and are not committed to the repository.

## Prerequisites

- Python 3.10 or newer
- [Ollama](https://ollama.com/) installed and running locally
- The chat and embedding models pulled into Ollama

Pull the models used by the current configuration:

```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

Make sure the Ollama service is available at the configured base URL, `http://localhost:11434`.

## Setup

Clone the repository and enter its directory:

```bash
git clone https://github.com/Aditya-sync/portfolio-rag-assistant.git
cd portfolio-rag-assistant
```

Create and activate a virtual environment:

```bash
python -m venv .venv

# Linux / macOS
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

> **Dependency note:** The current `requirements.txt` in this repository is empty. Add the packages used by the project before running the application. The imports in the source currently require `fastapi`, `pydantic`, `langchain-text-splitters`, `langchain-ollama`, and `langchain-chroma`. Install an appropriate compatible set in your environment.

## Add portfolio knowledge

Create the raw-data directory and add your own portfolio documents:

```bash
mkdir -p data/raw
```

Place Markdown or plain-text files inside `data/raw/`. For example:

```text
data/raw/
├── about.md
├── projects.md
├── skills.md
└── experience.md
```

Use clear, factual information. The assistant is instructed to answer only from the retrieved context and acknowledge when the documents do not contain enough information.

## Build the vector index

After adding or updating documents, run:

```bash
python scripts/build_index.py
```

This loads the source files, splits them into chunks, generates embeddings, and adds them to the persistent Chroma collection. Re-run the script whenever the source documents change.

## Run the API

Start the FastAPI development server from the repository root:

```bash
uvicorn api.main:app --reload
```

The API will be available at:

- Health/root endpoint: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- Interactive API documentation: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## API usage

### `GET /`

Checks that the API process is running.

Example response:

```json
{
  "status": "Portfolio RAG Assistant is running"
}
```

### `POST /ask`

Ask a question about the portfolio. The endpoint returns an answer and the source filenames used to construct its context.

Request:

```bash
curl -X POST "http://127.0.0.1:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{"question": "What machine learning projects has Aditya built?"}'
```

Example response shape:

```json
{
  "answer": "The response generated from the retrieved portfolio context.",
  "sources": ["projects.md", "skills.md"]
}
```

The answer and source names above illustrate the response format; actual results depend on the documents in your local knowledge base.

## Configuration

The current defaults are defined in `src/config.py`:

| Setting | Current value | Purpose |
| --- | --- | --- |
| `LLM_MODEL` | `llama3.2` | Local chat model |
| `EMBEDDING_MODEL` | `nomic-embed-text` | Local embedding model |
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama service URL |
| `CHROMA_COLLECTION_NAME` | `portfolio_rag` | Chroma collection |
| `CHUNK_SIZE` | `600` | Text chunk size |
| `CHUNK_OVERLAP` | `100` | Overlap between chunks |
| `TOP_K` | `4` | Number of chunks retrieved by default |

These values can be changed in `src/config.py`.

## Tests

The repository includes a retriever smoke test in `tests/test_retriever.py`. It expects a populated local Chroma index and portfolio documents to be available.

Run it from the repository root after building the index:

```bash
python -m pytest tests/
```

## Current scope and notes

- The API currently provides a minimal health endpoint and a single question-answering endpoint.
- Source documents are read from local `data/raw/`; add your own files before building the index.
- Chroma persists its index locally in `chroma_db/`.
- Ollama must be running locally with both configured models available.
- The current prompt is tailored to answering questions about Aditya's portfolio and asks the model not to invent information outside the retrieved context.
- This repository currently contains no frontend application; the API can be connected to a portfolio website or other client separately.

## Future improvements

- Add a polished portfolio chat interface.
- Add document-level citations or chunk references in API responses.
- Add configurable model and retrieval settings through environment variables.
- Add automated tests using isolated or mocked vector-store and LLM dependencies.
- Add a reproducible dependency lockfile and CI workflow.

## License

No license file is currently included in this repository. Add a `LICENSE` file before redistributing or reusing the project under an open-source license.
