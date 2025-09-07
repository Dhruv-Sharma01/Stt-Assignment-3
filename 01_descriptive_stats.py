# 01_descriptive_stats.py
"""
Step 1: Baseline Descriptive Statistics
- Total number of commits and files
- Average number of modified files per commit
- Distribution of fix types from LLM Inference
- Most frequently modified filenames/extensions
"""
import csv
from collections import Counter, defaultdict

DATASET = "bug_fixing_diffs_rectified.csv"  # Place your Lab 2 dataset here

commit_count = 0
file_count = 0
files_per_commit = []
fix_type_counter = Counter()
ext_counter = Counter()
filename_counter = Counter()

with open(DATASET, "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        commit_count += 1
        files = row.get("filename", "").split(",")
        files_per_commit.append(len(files))
        file_count += len(files)
        fix_type = row.get("llm_inference", "unknown")
        fix_type_counter[fix_type] += 1
        for fname in files:
            filename_counter[fname] += 1
            ext = fname.split(".")[-1] if "." in fname else ""
            ext_counter[ext] += 1

print(f"Total commits: {commit_count}")
print(f"Total files: {file_count}")
print(f"Average files per commit: {sum(files_per_commit)/commit_count:.2f}")
print(f"Top 10 fix types: {fix_type_counter.most_common(10)}")
print(f"Top 10 filenames: {filename_counter.most_common(10)}")
print(f"Top 10 extensions: {ext_counter.most_common(10)}")
