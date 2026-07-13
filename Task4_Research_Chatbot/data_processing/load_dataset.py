import json
import pandas as pd
from tqdm import tqdm

INPUT_FILE = "dataset/arxiv-metadata-oai-snapshot.json"
OUTPUT_FILE = "dataset/cs_papers.csv"

papers = []

print("Reading dataset...")

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    for line in tqdm(f):
        paper = json.loads(line)

        if "cs." in paper.get("categories", ""):
            papers.append({
                "title": paper.get("title", ""),
                "abstract": paper.get("abstract", "")
            })

df = pd.DataFrame(papers)

# Keep only first 1000 papers (enough for internship demo)
df = df.head(1000)

df.to_csv(OUTPUT_FILE, index=False)

print("Saved:", OUTPUT_FILE)