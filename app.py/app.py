
import streamlit as st

from src.ingest import load_documents
from src.chunking import create_chunks
from src.retriever import HybridRetriever
from src.generator import AnswerGenerator


st.set_page_config(
    page_title="Invest Telangana AI Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Invest Telangana Hybrid RAG Assistant")

st.write(
    "Ask questions about Invest Telangana using uploaded documents."
)


@st.cache_resource
def initialize_rag():

    documents = load_documents("data")

    if not documents:
        return None, None

    chunks = create_chunks(documents)

    retriever = HybridRetriever(chunks)

    generator = AnswerGenerator()

    return retriever, generator


try:
    retriever, generator = initialize_rag()

except Exception as error:
    st.error(f"Initialization error: {error}")
    retriever, generator = None, None


if retriever is None:

    st.warning(
        "No PDF documents found. "
        "Please add PDF files to the data folder."
    )

else:

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input(
        "Ask about Invest Telangana..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Searching documents..."):

                results = retriever.search(
                    question,
                    top_k=5
                )

                answer = generator.generate_answer(
                    question,
                    results
                )

                st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })
