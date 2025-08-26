# PDF Pal 📄🤝

![PDF Pal](https://github.com/ChidambaraRaju/pdf-pal-rag-document-assistant/blob/main/Asset/Image.png)

**Your friendly AI-powered assistant to chat with any PDF document. Ask questions, get summaries, and find information in seconds.**

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.25-orange?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-0.1-purple)](https://www.langchain.com/)

---

## 🎬 Demo

![PDF Pal Demo](https://github.com/ChidambaraRaju/pdf-pal-rag-document-assistant/blob/main/Asset/PDF%20Pal%20Gif.gif)  

---

## 🌟 Features

- **Interactive Chat Interface:** Ask questions in natural language and get answers directly from your documents.  
- **Multiple Document Support:** Upload one or more PDF files to create a unified knowledge base.  
- **Conversational Memory:** The assistant remembers the context of your conversation for relevant follow-up questions.  
- **Blazing Fast Responses:** Powered by the Groq LPU™ Inference Engine for a real-time chat experience.  
- **Secure & Private:** Your documents are processed locally, and API keys are stored securely in an environment file.  

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit  
- **LLM & Backend:** LangChain  
- **LLM Provider:** GroqCloud (using Llama 3)  
- **Embeddings:** Hugging Face (`sentence-transformers`)  
- **Vector Store:** FAISS (Facebook AI Similarity Search)  
- **PDF Processing:** PyPDF2  

---

## 🧠 How It Works

PDF Pal is built on a **Retrieval-Augmented Generation (RAG)** architecture. This allows the Large Language Model (LLM) to answer questions based on your private documents without retraining.

1. **Load & Chunk:** Extracts text from PDFs and splits it into smaller chunks.  
2. **Embed & Store:** Each chunk is turned into embeddings and stored in FAISS.  
3. **Retrieve & Generate:**  
   - Your question is converted into an embedding.  
   - FAISS finds the most relevant chunks.  
   - These chunks are passed to the LLM with your question.  
   - The LLM generates an accurate answer based only on the provided context.  

---

## 🚀 Getting Started

Follow these instructions to set up and run PDF Pal locally.

### 1. Clone the Repository  
```bash
git clone https://github.com/ChidambaraRaju/pdf-pal-rag-document-assistant
cd pdf-pal-rag-document-assistant
``` 

### 2. Create Project Files  
Inside the project directory, create three files:  
- `app.py`  
- `requirements.txt`  
- `.env`  

### 3. Create a Virtual Environment  

- **macOS/Linux:**  
  - `python3 -m venv venv`  
  - `source venv/bin/activate`  

- **Windows:**  
  - `python -m venv venv`  
  - `.\venv\Scripts\activate`  

### 4. Install Dependencies  
Install all required Python libraries:  

`pip install -r requirements.txt`  

### 5. Configure Environment Variables  
Sign up on **GroqCloud**, create an API key, and add it to your `.env` file:  


---

## ▶️ Run the Application

Start the Streamlit app:  

`streamlit run app.py`  

Your browser will open the app interface automatically.  

---

## 📦 Project Files

### 1. `app.py`  
Main Python code to run PDF Pal (Streamlit app, RAG pipeline, PDF handling, embeddings, retrieval).  

### 2. `requirements.txt`  
Contains dependencies:  
- streamlit  
- langchain  
- langchain-community  
- pypdf  
- faiss-cpu  
- python-dotenv  
- sentence-transformers  
- langchain-groq  
- langchain-core  

### 3. `.env`  
Environment file (replace with your actual Groq API key).  

---

## 📚 Sources

- [LangChain](https://www.langchain.com/)  
- [Streamlit](https://streamlit.io/)  
- [FAISS](https://github.com/facebookresearch/faiss)  
- [GroqCloud](https://groq.com/)  
- [Sentence Transformers](https://huggingface.co/sentence-transformers)  

---

# 💡 Future Improvements

This project is a great foundation. Here are some ideas for future enhancements:

- Display source chunks used for the answer
- Support for more document types (e.g., .docx, .txt, .md)
- Add a "Clear Chat" button to reset the conversation
- Allow users to choose different embedding models or LLMs
- Deploy the application to a cloud service like Streamlit Community Cloud or Hugging Face Spaces

# 📜 License

This project is licensed under the MIT License. See the LICENSE file for more details.

*Built with ❤️ and Python.*
