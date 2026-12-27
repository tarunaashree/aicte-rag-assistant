import csv, sys, time
sys.path.insert(0, "/home/tarunaa/ai-assistant")
from rag_baseline import ask

with open("/home/tarunaa/ai-assistant/eval_25q.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

out = []
for row in rows:
    t0 = time.perf_counter()
    ans, pages = ask(row["question"])
    dt = round(time.perf_counter() - t0, 2)
    row["cited_pages"] = ",".join(map(str, pages))
    row["latency_s"] = dt
    row["answer"] = ans.replace("\n", " ").strip()
    out.append(row)
    print(f"[{row['id']}] {dt}s pages={row['cited_pages']}")

fieldnames = ["id", "type", "question", "cited_pages", "grounded_ok", "latency_s", "notes", "answer"]
with open("/home/tarunaa/ai-assistant/eval_results.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
    w.writeheader()
    w.writerows(out)
