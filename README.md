# ChemLit-AI

ChemLit-AI is an AI-assisted chemistry literature mining system.  
It uses local large language models to extract structured information from chemistry papers and generate literature review summaries.

## Features

- Extract text from chemistry PDF papers
- Analyze papers using a local LLM via Ollama
- Generate structured JSON files
- Extract chemical systems, reaction types, metal complexes, photocatalysts, reagents, and advantages
- Perform simple literature statistics using pandas
- Generate a mini literature review from extracted paper data

## Workflow

PDF papers  
→ Text extraction  
→ Local LLM analysis  
→ Structured JSON  
→ Statistics  
→ Literature review generation

## Tech Stack

- Python
- pdfplumber
- Ollama
- Qwen2.5
- pandas
- JSON

## Project Structure

```text
ChemLit-AI/
├── app.py
├── analyze.py
├── review.py
├── README.md
├── sample_papers/
└── outputs/
```
## How to Run

Install dependencies:
```bash
pip install pdfplumber pandas ollama
```
Pull the local model:
```bash
ollama pull qwen2.5:7b
```
Run literature mining:
```bash
python app.py
```
Run statistics:
```bash
python analyze.py
```
Generate literature review:
```bash
python review.py
```

## Future Improvements
Extract reaction conditions such as solvent, temperature, yield, and catalyst loading
Build a web interface with Streamlit
Add RAG-based literature question answering
Generate LaTeX tables automatically
Build a chemistry paper database