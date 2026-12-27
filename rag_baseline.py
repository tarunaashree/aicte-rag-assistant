import json, urllib.request
from pypdf import PdfReader

reader = PdfReader("/home/tarunaa/ai-assistant/AICTE_CS_AIML.pdf")
chunks = []
for i, page in enumerate(reader.pages):
    txt = " ".join((page.extract_text() or "").split())
    for j in range(0, len(txt), 800):
        chunks.append({"page": i + 1, "text": txt[j:j+1000]})

def ask(question: str):
    q_terms = set(question.lower().split())
    top = sorted(chunks, key=lambda c: sum(t in c["text"].lower() for t in q_terms), reverse=True)[:3]
    ctx = "\n\n".join(f"[p.{c['page']}] {c['text']}" for c in top)
    payload = {
        "model": "qwen3:0.6b",
        "think": False,
        "stream": False,
        "messages": [
            {"role": "system", "content": "Answer only from context with [p.X] citations. If absent, say unknown."},
            {"role": "user", "content": f"Context:\n{ctx}\n\nQuestion: {question}"}
        ]
    }
    req = urllib.request.Request(
        "http://127.0.0.1:11434/api/chat",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    res = json.loads(urllib.request.urlopen(req, timeout=120).read())
    return res["message"]["content"], [c["page"] for c in top]

print(ask("What are the core AI/ML courses and credit requirements?"))
