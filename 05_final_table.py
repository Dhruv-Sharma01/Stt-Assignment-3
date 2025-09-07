# 05_final_table.py
"""
Step 5: Final Table Assembly
- Combine all metrics and classifications into the final output CSV
"""
import csv

DATASET = "classification_agreement.csv"
OUTPUT = "lab2_final_table.csv"

with open(DATASET, "r") as infile, open(OUTPUT, "w", newline="") as outfile:
    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()
    for row in reader:
        writer.writerow(row)
print(f"Final Lab 2 table written to {OUTPUT}")
