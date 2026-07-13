import streamlit as st
import faiss
import pickle
from sentence_transformers import SentenceTransformer
from llm.generate_answer import generate_answer
from paper_search import search_papers
from summarizer import summarize_paper

st.set_page_config(page_title="Research Paper Expert Chatbot", layout="wide")

st.title("📚 Research Paper Expert Chatbot")
st.write("Ask questions about Computer Science research papers.")


@st.cache_resource
def load_resources():
    index = faiss.read_index("vectorstore/faiss_index.index")

    with open("vectorstore/chunks.pkl", "rb") as f:
        chunks = pickle.load(f)

    model = SentenceTransformer("all-MiniLM-L6-v2")

    return index, chunks, model


index, chunks, model = load_resources()


def search(query, top_k=5):

    embedding = model.encode([query]).astype("float32")

    distances, indices = index.search(embedding, top_k)

    context = ""

    papers = []

    for idx in indices[0]:
        papers.append(chunks.iloc[idx]["title"])
        context += chunks.iloc[idx]["chunk"] + "\n\n"

    return context, papers


# ==========================
# Chatbot
# ==========================

question = st.text_input("Enter your question")

if st.button("Ask"):

    if question:

        with st.spinner("Searching papers..."):
            context, papers = search(question)

        with st.spinner("Generating answer..."):
            answer = generate_answer(question, context)

        st.subheader("Answer")
        st.write(answer)

        st.subheader("Relevant Papers")

        for paper in papers:
            st.write("•", paper)


# ==========================
# Paper Search
# ==========================

# ==========================
# Paper Search
# ==========================

st.markdown("---")

st.header("🔍 Search Research Papers")

keyword = st.text_input("Enter paper title or keyword")

if st.button("Search Papers"):

    papers = search_papers(keyword)

    if papers:

        st.success(f"Showing first {min(10, len(papers))} of {len(papers)} papers")

        for i, paper in enumerate(papers[:10]):

            st.subheader(paper["title"])

            if st.button(
                f"Summarize - {paper['title'][:30]}",
                key=f"summary_{i}"
            ):

                summary = summarize_paper(
                    paper["title"],
                    paper["abstract"]
                )

                st.write(summary)

    else:
        st.warning("No papers found.")