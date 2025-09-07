# 03_change_magnitude.py
"""
Step 3: Change Magnitude Metrics
- Compute semantic similarity using CodeBERT
- Compute token similarity using SacreBLEU
- Add Semantic_Similarity and Token_Similarity columns
"""
import csv
from transformers import AutoTokenizer, AutoModel
import torch
import sacrebleu

DATASET = "structural_metrics.csv"
OUTPUT = "change_magnitude_metrics.csv"

# Load CodeBERT
tokenizer = AutoTokenizer.from_pretrained("microsoft/codebert-base")
model = AutoModel.from_pretrained("microsoft/codebert-base")

def codebert_similarity(code1, code2):
    inputs1 = tokenizer(code1, return_tensors="pt", truncation=True, max_length=256)
    inputs2 = tokenizer(code2, return_tensors="pt", truncation=True, max_length=256)
    with torch.no_grad():
        emb1 = model(**inputs1).last_hidden_state.mean(dim=1)
        emb2 = model(**inputs2).last_hidden_state.mean(dim=1)
    sim = torch.nn.functional.cosine_similarity(emb1, emb2).item()
    return sim

def bleu_similarity(code1, code2):
    # BLEU expects list of references and a hypothesis
    bleu = sacrebleu.corpus_bleu([code2], [[code1]])
    return bleu.score / 100.0  # Normalize to [0,1]

with open(DATASET, "r") as infile, open(OUTPUT, "w", newline="") as outfile:
    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames + ["Semantic_Similarity", "Token_Similarity"]
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()
    for row in reader:
        src_before = row.get("source_code_before", "")
        src_after = row.get("source_code_current", "")
        try:
            sem_sim = codebert_similarity(src_before, src_after)
        except Exception:
            sem_sim = 0.0
        try:
            tok_sim = bleu_similarity(src_before, src_after)
        except Exception:
            tok_sim = 0.0
        row.update({
            "Semantic_Similarity": sem_sim,
            "Token_Similarity": tok_sim
        })
        writer.writerow(row)
print(f"Change magnitude metrics written to {OUTPUT}")
