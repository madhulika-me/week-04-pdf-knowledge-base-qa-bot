from pathlib import Path
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DOC_DIR = Path(__file__).parent / "documents"
docs = {p.name: p.read_text(encoding="utf-8") for p in DOC_DIR.glob("*.txt")}
chunks = [
    {"text":"Students may borrow up to four books. The normal loan period is fourteen calendar days.","source_id":"LIB-001","filename":"library_membership.txt","page":1},
    {"text":"The library is open Monday to Friday from 9 AM to 6 PM. Saturday hours are 10 AM to 2 PM.","source_id":"LIB-002","filename":"library_hours.txt","page":1},
    {"text":"For one or two working days of leave, submit the request within two working days after returning. Longer leave needs prior department approval whenever possible.","source_id":"HANDBOOK-LEAVE-004","filename":"leave_policy.txt","page":1}
]
vectorizer = TfidfVectorizer()
matrix = vectorizer.fit_transform([x["text"] for x in chunks])

def retrieve(query, top_k=2):
    if not isinstance(query, str) or not query.strip():
        return []
    if top_k < 1:
        raise ValueError("top_k must be at least 1")
    scores = cosine_similarity(vectorizer.transform([query]), matrix)[0]
    return [{**chunks[i], "score":float(scores[i])} for i in np.argsort(scores)[::-1][:top_k]]

def answer_question(query):
    matches = retrieve(query)
    if not matches or matches[0]["score"] < 0.05:
        return "I could not find supporting information in the fictional knowledge base."
    item = matches[0]
    return f"Based on {item['source_id']} ({item['filename']}, page {item['page']}): {item['text']}"

if __name__ == "__main__":
    print("Fictional Library & Examination Q&A Bot")
    while True:
        question = input("\\nAsk a question (or type exit): ").strip()
        if question.lower() == "exit":
            break
        print(answer_question(question))
