@'
# 100 Next Gen AI Engineers Training – Cohort 4: Assignments

**Participant:** Nithin Gowtham

This repository contains my solutions to the three assignments of the training programme.

| # | Assignment | Folder | Main file |
|---|---|---|---|
| 1 | Diabetes Prediction using Machine Learning | [Assignment-1-Diabetes-Prediction](Assignment-1-Diabetes-Prediction) | `Diabetes_Prediction_ML.ipynb` |
| 2 | Prompt Engineering on Real-World Scenarios | [Assignment-2-Prompt-Engineering](Assignment-2-Prompt-Engineering) | `Assignment_2_Prompt_Engineering.md` |
| 3 | RAG – Knowledge Assistant | [Assignment-3-RAG-Knowledge-Assistant](Assignment-3-RAG-Knowledge-Assistant) | `RAG_Knowledge_Assistant.ipynb` |

---

## Assignment 1 – Diabetes Prediction using Machine Learning
End-to-end classification pipeline on the diabetes dataset (768 patients, 8 medical features).

- **EDA:** dataset shape, data types, statistical summary, class balance, correlations, feature distributions
- **Preprocessing:** zeros that are impossible in a real patient (Glucose, BloodPressure, SkinThickness, Insulin, BMI) treated as missing values; median imputation and standard scaling inside a scikit-learn `Pipeline` (no data leakage); stratified 80/20 train-test split
- **Model:** Logistic Regression, with the reasons it suits this problem
- **Evaluation:** training vs test accuracy, precision, recall, F1-score, confusion matrix, ROC-AUC, 5-fold cross-validation, decision-threshold analysis and feature importance

| Metric | Result |
|---|---|
| Training accuracy | 79.6% |
| Test accuracy | 70.8% (baseline: 64.9%) |
| ROC-AUC | 0.81 |
| 5-fold CV accuracy | 78.8% ± 1.9% |

## Assignment 2 – Prompt Engineering on Real-World Scenarios
Thirteen prompt-design problems across ambiguity, adversarial inputs, multi-step reasoning, few-shot vs zero-shot, output control, self-critique and failure recovery. Each answer contains:
1. A complete prompt that can be used as-is
2. Why this structure, why this technique (zero-shot / few-shot / CoT), and the failure modes it prevents
3. At least one alternative design, with its trade-off

The final challenge (Q13) designs a prompting strategy for a consulting assistant: separate prompts for extraction, reasoning and validation, with a layered approach to reducing hallucinations.

## Assignment 3 – Retrieval-Augmented Generation (RAG) Knowledge Assistant
A question-answering system that answers only from the content of a PDF and cites its sources.

- **Document processing:** PDF loading, text-quality analysis, table repair (rows rebuilt with pdfplumber), header/footer removal, section-aware chunking by token count
- **Embeddings and vector database:** `BAAI/bge-small-en-v1.5` (SentenceTransformers) stored in a FAISS index
- **Retrieval:** dense, BM25 keyword and hybrid search (reciprocal rank fusion); experiments with k = 3, 5, 7 and different chunk sizes, measured on a labelled test set
- **Generation:** a grounded prompt requiring `[S#]` citations and refusing out-of-scope questions; automatic checks for citations and numbers not found in the source
- **Application:** a `RAGAssistant` class and a Gradio web interface for real-time Q&A
- **Dataset:** `troubleshooting_runbook.pdf` (synthetic demo document provided by the trainer)

---

## How to run
1. Open a notebook in **Google Colab** (File → Upload notebook) and choose **Runtime → Run all**.
2. Upload the data file when asked (`diabetes.csv` or `troubleshooting_runbook.pdf`).
3. Assignment 3 only: add a free Gemini API key in Colab **Secrets** as `GEMINI_API_KEY`.

## Tech stack
Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, pypdf, pdfplumber, SentenceTransformers, FAISS, rank-bm25, Google Gemini API, Gradio
'@ | Set-Content -Path README.md -Encoding UTF8

@'
.ipynb_checkpoints/
__pycache__/
.env
rag_store_*/
'@ | Set-Content -Path .gitignore -Encoding UTF8
