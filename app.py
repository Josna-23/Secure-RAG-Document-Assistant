
import streamlit as st

from src.document_processor import extract_text_from_pdf
from src.text_chunker import split_text_into_chunks
from src.embedding_generator import generate_embeddings
from src.vector_store import store_embeddings
from src.rag_pipeline import ask_question


st.set_page_config(
    page_title="Secure RAG Document Assistant",
    page_icon="📄",
    layout="wide"
)

st.title("Secure RAG Document Assistant")

st.write(
    "Upload a PDF, ask questions, and get answers "
    "with supporting document sources."
)

# PDF Upload
uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

# Process PDF
if uploaded_file is not None:

    if st.button("Process PDF"):

        try:

            with open(
                "data/documents/uploaded.pdf",
                "wb"
            ) as file:

                file.write(uploaded_file.getbuffer())

            with st.spinner("Processing PDF..."):

                text = extract_text_from_pdf(
                    "data/documents/uploaded.pdf"
                )

                if not text.strip():

                    st.error("No readable text found in this PDF.")

                else:

                    chunks = split_text_into_chunks(text)

                    embeddings = generate_embeddings(chunks)

                    store_embeddings(chunks, embeddings)

                    st.session_state["pdf_processed"] = True

                    st.success("PDF processed successfully!")

                    st.write("Total chunks:", len(chunks))

        except Exception as e:

            st.error(f"PDF processing failed: {e}")


# Question Answering
if st.session_state.get("pdf_processed", False):

    st.divider()

    st.subheader("Ask Questions")

    question = st.text_input(
        "Enter your question about the PDF"
    )

    if st.button("Get Answer"):

        if question.strip():

            try:

                with st.spinner("Generating answer..."):

                    answer, sources = ask_question(question)

                st.subheader("Answer")

                st.write(answer)

                st.subheader("Sources")

                if sources:

                    for source in sources:

                        with st.expander(
                            f"File: {source['filename']} | "
                            f"Chunk: {source['chunk_id']}"
                        ):

                            st.write(source["text"])

                            st.write(
                                "Distance:",
                                round(source["distance"], 4)
                            )

                else:

                    st.info("No relevant sources found.")

            except Exception as e:

                st.error(f"Something went wrong: {e}")

        else:

            st.warning("Please enter a question.")

else:

    st.info("Upload and process a PDF to start asking questions.")
