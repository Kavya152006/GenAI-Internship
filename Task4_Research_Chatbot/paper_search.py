import pickle

with open("vectorstore/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)


def search_papers(keyword):
    keyword = keyword.lower()

    papers = []

    seen = set()

    for _, row in chunks.iterrows():

        title = str(row["title"])

        if keyword in title.lower():

            if title not in seen:

                seen.add(title)

                papers.append({
                    "title": title,
                    "abstract": row["chunk"]
                })

    return papers