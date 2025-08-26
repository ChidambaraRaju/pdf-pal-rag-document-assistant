import streamlit as st
import os
from dotenv import load_dotenv
from PyPDF2 import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import FAISS
from langchain.memory import ConversationBufferMemory
from langchain_groq import ChatGroq
from langchain.chains.retrieval import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains.history_aware_retriever import create_history_aware_retriever
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage,AIMessage

#************************************ Helper Functions ******************************************

def get_pdf_text(pdf_docs):
    """Extracts text from a list of uploaded PDF documents."""
    text = ""
    for pdf in pdf_docs:
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            text += page.extract_text()
    return text

def get_text_chunks(text):
    """Splits the text into smaller chunks"""
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    text_chunks = text_splitter.split_text(text)
    return text_chunks

@st.cache_resource(show_spinner=False)
def get_embedding_model():
    """Load and cache the HuggingFace embedding model."""
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def get_vectorstore(text_chunks):
    """Creates a vector store from the text chunks"""
    embeddings = get_embedding_model()
    vector_Store = FAISS.from_texts(texts=text_chunks, embedding=embeddings)
    return vector_Store

def get_retrieval_chain(vector_store):
    """Creates the main retrieval chain"""
    llm = ChatGroq(model = "llama-3.3-70b-versatile", temperature=0.1)
    retriever = vector_store.as_retriever()
    
    contextualize_q_system_prompt = """Given a chat history and the latest user question which might reference context
    in the chat history, formulate a standalone question which can be understood without the chat history. DO NOT answer 
    the question. Just formulate if it is needed otherwise return it as it is.
    """
    
    contextualize_q_prompt = ChatPromptTemplate.from_messages([
        ("system", contextualize_q_system_prompt),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}")
    ])
    history_aware_retriever = create_history_aware_retriever(llm=llm, retriever=retriever, prompt=contextualize_q_prompt)
    
    qa_system_prompt = """You are an assistant for question-answering tasks. Use the following pieces of context to answer the question at the end.
    If you don't know the answer, just say that you don't know, don't try to make up an answer. Use three sentences maximum and keep the answer as concise as possible.
    Context: {context}
    """
    qa_prompt = ChatPromptTemplate.from_messages([
        ("system", qa_system_prompt),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}")
    ])
    
    question_answer_chain = create_stuff_documents_chain(llm=llm, prompt=qa_prompt)
    
    rag_chain = create_retrieval_chain(history_aware_retriever, question_answer_chain)
    return rag_chain

def handle_userinput(user_question):
    """Handles user input and the conversation flow."""
    if st.session_state.retrieval_chain is None:
        st.warning("Please upload and process your documents before asking a question.")
        return

    response = st.session_state.retrieval_chain.invoke({
        "chat_history": st.session_state.chat_history,
        "input": user_question
    })
    
    st.session_state.chat_history.append(HumanMessage(content=user_question))
    st.session_state.chat_history.append(AIMessage(content=response["answer"]))

    # Display chat history
    for i, message in enumerate(st.session_state.chat_history):
        if isinstance(message, HumanMessage):
            st.write(f"**You:** {message.content}")
        elif isinstance(message, AIMessage):
            st.write(f"**Bot:** {message.content}")

#*************************************************** Streamlit App ***************************************

def main():
    load_dotenv()
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
    st.set_page_config(page_title="PDF Pal", page_icon=":books:")

    # Initialize session state variables
    if "retrieval_chain" not in st.session_state:
        st.session_state.retrieval_chain = None
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    st.header("PDF Pal - Your PDF Assistant 🚀")
    user_question = st.text_input("Ask a question about your documents:")
    if user_question:
        handle_userinput(user_question)

    with st.sidebar:
        st.subheader("Your documents")
        pdf_docs = st.file_uploader(
            "Upload your PDFs here and click on 'Process'", accept_multiple_files=True)
        if st.button("Process"):
            if pdf_docs:
                with st.spinner("Processing..."):
                    raw_text = get_pdf_text(pdf_docs)
                    text_chunks = get_text_chunks(raw_text)
                    vectorstore = get_vectorstore(text_chunks)
                    
                    # Create and store the chain in session state
                    st.session_state.retrieval_chain = get_retrieval_chain(vectorstore)
                    st.session_state.chat_history = [] # Reset history on new processing
                    st.success("Done!")
            else:
                st.warning("Please upload at least one PDF file.")

if __name__ == '__main__':
    main()