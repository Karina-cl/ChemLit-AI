import os
import json
import re
import pdfplumber
import ollama

PDF_FOLDER = "sample_papers"
OUTPUT_FOLDER = "outputs"
MODEL_NAME = "qwen2.5:7b"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def extract_text_from_pdf(pdf_path):
    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    text = text.replace("\n", " ")
    text = " ".join(text.split())

    return text


def clean_json_output(result):
    result = result.strip()

    result = re.sub(r"^```json", "", result)
    result = re.sub(r"^```", "", result)
    result = re.sub(r"```$", "", result)

    result = result.strip()

    return result


for filename in os.listdir(PDF_FOLDER):
    if not filename.endswith(".pdf"):
        continue

    pdf_path = os.path.join(PDF_FOLDER, filename)

    print(f"Analyzing {filename}...")

    text = extract_text_from_pdf(pdf_path)
    paper_text = text[:2500]

    prompt = f"""
You are a chemistry literature mining AI.

Analyze the following chemistry paper.

Return ONLY valid JSON.
Do not use markdown.
Do not explain anything outside JSON.

Important:
Do not force every paper to have a catalyst.
If a field is not clearly mentioned, use "" or [].
Distinguish catalyst, reagent, photosensitizer, halogen bond donor, and metal complex.

Required JSON format:

{{
  "paper_title": "",
  "authors": [],
  "journal": "",
  "year": "",
  "research_topic": "",
  "reaction_type": "",
  "chemical_system": "",
  "metal_catalyst": "",
  "organocatalyst": "",
  "photocatalyst": "",
  "halogen_bond_donor": "",
  "metal_complex": "",
  "key_reagents": [],
  "substrates": [],
  "methods": [],
  "advantages": [],
  "limitations": [],
  "future_directions": []
}}

Paper:
{paper_text}
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    result = response["message"]["content"]
    result = clean_json_output(result)

    output_name = filename.replace(".pdf", ".json")
    output_path = os.path.join(OUTPUT_FOLDER, output_name)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(result)

    print(f"Saved: {output_path}")

print("All papers analyzed!")