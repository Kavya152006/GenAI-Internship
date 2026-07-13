import pandas as pd

INPUT_FILE = "dataset/cs_papers.csv"
OUTPUT_FILE = "dataset/chunks.csv"

print("Loading papers...")

df = pd.read_csv(INPUT_FILE)

chunks = []

for _, row in df.iterrows():

    text = str(row["abstract"])

    # Split every 500 characters
    for i in range(0, len(text), 500):

        chunk = text[i:i + 500]

        chunks.append({
            "title": row["title"],
            "chunk": chunk
        })

chunk_df = pd.DataFrame(chunks)

chunk_df.to_csv(OUTPUT_FILE, index=False)

print("==============================")
print("Saved:", OUTPUT_FILE)
print("Total Chunks:", len(chunk_df))
print("==============================")