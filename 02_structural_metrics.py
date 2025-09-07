# 02_structural_metrics.py
"""
Step 2: Structural Metrics with radon
- For each file, run radon on source code before and after
- Extract MI, CC, LOC
- Compute changes and add columns
"""
import csv
import os
from radon.metrics import mi_visit
from radon.complexity import cc_visit
from radon.raw import analyze

DATASET = "bug_fixing_diffs_rectified.csv"
OUTPUT = "structural_metrics.csv"

def get_metrics(code):
    try:
        mi = mi_visit(code, True)
        cc = sum([block.complexity for block in cc_visit(code)])
        loc = analyze(code).loc
        return mi, cc, loc
    except Exception:
        return 0, 0, 0


with open(DATASET, "r") as infile, open(OUTPUT, "w", newline="") as outfile:
    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames + [
        "MI_Before", "MI_After", "CC_Before", "CC_After", "LOC_Before", "LOC_After",
        "MI_Change", "CC_Change", "LOC_Change"
    ]
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()
    for i, row in enumerate(reader):
        if i >= 100:
            break
        src_before = row.get("source_code_before", "")
        src_after = row.get("source_code_current", "")
        mi_b, cc_b, loc_b = get_metrics(src_before)
        mi_a, cc_a, loc_a = get_metrics(src_after)
        row.update({
            "MI_Before": mi_b,
            "MI_After": mi_a,
            "CC_Before": cc_b,
            "CC_After": cc_a,
            "LOC_Before": loc_b,
            "LOC_After": loc_a,
            "MI_Change": mi_a - mi_b,
            "CC_Change": cc_a - cc_b,
            "LOC_Change": loc_a - loc_b
        })
        writer.writerow(row)
print(f"Structural metrics written to {OUTPUT} (first 100 rows)")
