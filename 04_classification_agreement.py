# 04_classification_agreement.py
"""
Step 4: Classification & Agreement
- Classify each commit as Major/Minor based on Semantic and Token Similarity
- Add Semantic_class, Token_class, Classes_Agree columns
"""
import csv

DATASET = "change_magnitude_metrics.csv"
OUTPUT = "classification_agreement.csv"

SEMANTIC_THRESHOLD = 0.80
TOKEN_THRESHOLD = 0.75

with open(DATASET, "r") as infile, open(OUTPUT, "w", newline="") as outfile:
    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames + ["Semantic_class", "Token_class", "Classes_Agree"]
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()
    for row in reader:
        sem_sim = float(row.get("Semantic_Similarity", 0))
        tok_sim = float(row.get("Token_Similarity", 0))
        sem_class = "Minor" if sem_sim >= SEMANTIC_THRESHOLD else "Major"
        tok_class = "Minor" if tok_sim >= TOKEN_THRESHOLD else "Major"
        agree = "YES" if sem_class == tok_class else "NO"
        row.update({
            "Semantic_class": sem_class,
            "Token_class": tok_class,
            "Classes_Agree": agree
        })
        writer.writerow(row)
print(f"Classification and agreement written to {OUTPUT}")
