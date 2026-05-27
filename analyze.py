import os
import json
import pandas as pd

folder = "outputs"

data = []

for file in os.listdir(folder):
    if file.endswith(".json"):
        path = os.path.join(folder, file)

        with open(path, "r", encoding="utf-8") as f:
            paper = json.load(f)

            data.append({
                "title": paper.get("paper_title", ""),
                "reaction_type": paper.get("reaction_type", ""),
                "metal_catalyst": paper.get("metal_catalyst", ""),
                "organocatalyst": paper.get("organocatalyst", ""),
                "photocatalyst": paper.get("photocatalyst", ""),
                "halogen_bond_donor": paper.get("halogen_bond_donor", ""),
                "metal_complex": paper.get("metal_complex", ""),
                "chemical_system": paper.get("chemical_system", "")
            })

df = pd.DataFrame(data)

print(df)

print("\nReaction type statistics:\n")
print(df["reaction_type"].value_counts())

print("\nHalogen bond donor statistics:\n")
print(df["halogen_bond_donor"].value_counts())

print("\nMetal complex statistics:\n")
print(df["metal_complex"].value_counts())

print("\nPhotocatalyst statistics:\n")
print(df["photocatalyst"].value_counts())