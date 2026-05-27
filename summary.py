import os
import json

folder = "outputs"

papers = []

for file in os.listdir(folder):

    if file.endswith(".json"):

        with open(os.path.join(folder, file), "r", encoding="utf-8") as f:

            papers.append(json.load(f))

print("=== Literature Summary ===\n")

for paper in papers:

    print(f"Title: {paper['paper_title']}")
    print(f"Metal complex: {paper.get('metal_complex', 'N/A')}")
    print(f"Photocatalyst: {paper.get('photocatalyst', 'N/A')}")
    print(f"Reaction: {paper.get('reaction_type', 'N/A')}")
    print()