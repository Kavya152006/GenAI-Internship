import streamlit as st
from retrieval.retriever import retrieve_answer
from utils.entity_recognition import recognize_entities

st.set_page_config(page_title="Medical Q&A Chatbot", page_icon="🩺")

st.title("🩺 Medical Q&A Chatbot")
st.write("Ask any medical question based on the MedQuAD dataset.")

question = st.text_input("Enter your medical question:")

if st.button("Get Answer"):

    if question.strip() == "":
        st.warning("Please enter a question.")
    else:

        entities = recognize_entities(question)

        st.subheader("Detected Medical Entities")

        found = False

        for key, value in entities.items():
            if value:
                st.write(f"**{key}:** {', '.join(value)}")
                found = True

        if not found:
            st.write("No medical entities detected.")

        results = retrieve_answer(question)

        if results:
            st.subheader("Answer")
            st.write(results[0]["answer"])
        else:
            st.error("No relevant answer found.")