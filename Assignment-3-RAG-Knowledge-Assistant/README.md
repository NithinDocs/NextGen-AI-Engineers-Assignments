# Assignment 3 – Retrieval-Augmented Generation (RAG): Machine Learning Knowledge Assistant

**Participant:** Nithin Gowtham S

A question-answering application that answers technical questions **only from the content of a PDF**, cites the source passage for every statement, and refuses questions the document does not cover.

**Main file:** [`RAG_Knowledge_Assistant.ipynb`](RAG_Knowledge_Assistant.ipynb) (saved with all outputs)

| File | Description |
|---|---|
| `RAG_Knowledge_Assistant.ipynb` | The complete solution: Parts 1–5 of the assignment |
| `intro-to-ml-book.pdf` | Main knowledge base: *Introduction to Machine Learning with Python* (Müller & Guido), 392 pages |
| `troubleshooting_runbook.pdf` | Second knowledge base: synthetic troubleshooting runbook provided by the trainer, 7 pages |
| `Assignment_3_Brief.pdf` | The assignment brief |

## Pipeline
```
PDF → text extraction → cleaning → section-aware token chunking
    → embeddings (BAAI/bge-small-en-v1.5) → FAISS vector index
    → query → hybrid retrieval (dense + BM25) → top-5 chunks
    → grounded prompt with [S#] citations → LLM → automatic grounding checks → answer + sources
```

## What the notebook covers
| Part | Content |
|---|---|
| 1. Data understanding and preprocessing | Text extracted from all pages; structure explored (pages, words, chapters from the PDF outline); text-quality issues measured (736 hyphenated line breaks, running headers/footers, flattened tables, code cells, front matter and index pages) and fixed; section-aware chunking by token count with overlap and chapter/section/page metadata |
| 2. Embeddings and vector database | `BAAI/bge-small-en-v1.5` (384 dimensions, normalised vectors, query instruction prefix) stored in a FAISS exact cosine-similarity index, saved to disk with chunk metadata; example retrieved chunks for a sample query |
| 3. Retrieval pipeline | Dense, BM25 and hybrid (reciprocal rank fusion) search; experiment over chunk size (250 / 400 / 500 tokens), retrieval mode and k = 3 / 5 / 7, measured with Hit@k and MRR@k on 27 labelled questions |
| 4. Answer generation | Local open-source LLM (`Qwen2.5-3B-Instruct`, no API key needed; Gemini used automatically if `GEMINI_API_KEY` is set); grounded prompt design with explanation; sample questions and answers; evidence of grounding (answer next to the cited passage); out-of-scope refusals; automatic grounding checks on every answer |
| 5. End-to-end application | `RAGAssistant` class (PDF in, cited answers out) and a Gradio web interface for real-time Q&A; demonstration of multiple queries |

## Results
| Item | Result |
|---|---|
| Chunks (chosen setting: 500 tokens, 100 overlap) | 449 for the book, 23 for the runbook |
| Retrieval hit rate at k = 5 | 100% of labelled questions, for every chunk size and mode tested |
| Best ranking quality (MRR@5) | 1.00 on the book, 0.96 on the runbook (hybrid, 500-token chunks) |
| Out-of-scope questions refused | 3 of 3 |
| In-scope answers passing all grounding checks (valid citations, no unsupported numbers, no weakly supported sentences) | 26 of 27 (book 13 of 14, runbook 13 of 13) |

**Manual review:** reading the answers against the sources, they are mostly accurate, but the small 3B model can still reverse a detail while citing the correct passage. One example is documented in the notebook (Part 4.5). Using a larger LLM (Gemini, enabled with `GEMINI_API_KEY`) is the main recommended improvement.

## How to run
1. Open the notebook in **Google Colab** and upload the two PDFs (or run it in Jupyter with the PDFs in the same folder).
2. Choose **Runtime → Run all**. A GPU runtime is faster but not required.
3. Optional: add a free Gemini API key in Colab **Secrets** as `GEMINI_API_KEY` to use Gemini instead of the local model.
4. The last cell opens the Gradio web app (in Colab it also prints a public link).

## Tech stack
pypdf, pdfplumber, SentenceTransformers, FAISS, rank-bm25, Hugging Face Transformers, Google Gemini API (optional), Gradio, pandas, matplotlib
