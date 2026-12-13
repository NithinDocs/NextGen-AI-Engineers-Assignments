"""Temporary: compare prompt variants on the questions the 3B model refused. Deleted after use."""
import json, re, sys
import nbformat

nb = nbformat.read("RAG_Knowledge_Assistant.ipynb", 4)
cells = [c.source for c in nb.cells if c.cell_type == "code"]
stop = next(i for i, c in enumerate(cells) if "def print_answer" in c)
g = {"__name__": "__main__", "display": print}
for src in cells[: stop + 1]:
    if src.lstrip().startswith(("fig", "fig,")) or "plt.subplots" in src:
        continue
    exec(src.replace("plt.show()", "plt.close('all')"), g)

REFUSAL = g["REFUSAL"]
SYSTEM_A = g["SYSTEM_PROMPT"].replace(
    "4. If the sources do not contain the answer, reply with exactly this sentence and nothing else:",
    "4. Only if NONE of the sources contains information about the question, reply with exactly this sentence and nothing else:")

def user_a(question, results):
    return (f"{g['FORMAT_EXAMPLE']}\n\nNow the real task.\n\n<sources>\n{g['build_context'](results)}\n</sources>\n\n"
            f"<question>\n{question}\n</question>\n\n"
            "Answer the question using the sources above. End every sentence with its citation, e.g. [S1].\nAnswer:")

def user_b(question, results):
    return (f"<sources>\n{g['build_context'](results)}\n</sources>\n\n<question>\n{question}\n</question>\n\n"
            "Answer the question using the sources above. End every sentence with its citation, e.g. [S1].\nAnswer:")

VARIANTS = {"A_example_no_end_refusal": (SYSTEM_A, user_a), "B_no_example": (SYSTEM_A, user_b)}
book, rb = g["final_stores"]["ml_book"], g["final_stores"]["runbook"]
QS = [(book, "What is the difference between overfitting and underfitting?"),
      (book, "What does the gamma parameter control in a kernel SVM with an RBF kernel?"),
      (book, "What is the difference between StandardScaler, RobustScaler, MinMaxScaler and Normalizer?"),
      (book, "Why should preprocessing be done inside cross-validation instead of before it?"),
      (book, "How does DBSCAN work and what do eps and min_samples mean?"),
      (rb, "What is the default access token TTL to restore after ERR-401 spikes?"),
      (rb, "What caused the cluster of gateway timeouts in the week of 10 August 2026?"),
      (rb, "How many days before expiry should TLS certificate alerts fire?"),
      (rb, "A pod keeps restarting with exit code 137. What do I do?"),
      (rb, "Does kubectl rollout undo revert database migrations?"),
      (book, "How does the self-attention mechanism in transformer models work?"),
      (book, "Who won the 2011 Cricket World Cup?"),
      (rb, "How do I configure consumer lag alerts for Kafka?")]
llm = g["llm"]
out = []
for name, (system, user) in VARIANTS.items():
    for store, q in QS:
        res = store.search(q, k=5, mode=g["DEFAULT_MODE"])
        ans = llm.generate(system, user(q, res))
        chk = g["grounding_report"](ans, res)
        out.append({"variant": name, "question": q, "answer": ans, "check": chk})
        print(name, "|", q[:60], "| refused:", chk["refused"], "| cites:", chk["citations"], "| weak:", len(chk["weakly_supported_sentences"]), flush=True)
json.dump(out, open("prompt_test_results.json", "w"), indent=1)
