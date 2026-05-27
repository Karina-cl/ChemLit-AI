import os
import json
import ollama

folder = "outputs"
papers = []

for file in os.listdir(folder):
    if file.endswith(".json"):
        with open(os.path.join(folder, file), "r", encoding="utf-8") as f:
            try:
                papers.append(json.load(f))
            except json.JSONDecodeError:
                print(f"Skipped invalid JSON: {file}")

papers_text = json.dumps(papers, ensure_ascii=False, indent=2)

prompt = f"""
You are a chemistry literature review assistant.

Based on the following extracted paper data, write a mini literature review.

Do NOT list papers one by one.
Compare and synthesize across papers.

Write in academic English.

Structure:
1. Research background
2. Main chemical systems
3. Common methods and mechanisms
4. Advantages and limitations
5. Future research directions

Extracted paper data:
{papers_text}
"""

response = ollama.chat(
    model="qwen2.5:7b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

review = response["message"]["content"]

with open("outputs/literature_review.txt", "w", encoding="utf-8") as f:
    f.write(review)

print(review)
print("\nSaved to outputs/literature_review.txt")