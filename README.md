# 🎓 AI Academic Tutor using Retrieval-Augmented Generation (RAG)

An intelligent academic question-answering system that retrieves relevant information from academic documents and generates accurate, context-aware answers with citations.

This project implements a Retrieval-Augmented Generation (RAG) pipeline to ensure answers are grounded in authentic sources rather than relying solely on a language model.

---

## 🚀 Features

- 📚 Answers grounded in academic documents
- 🧠 Semantic search using vector embeddings
- 🔎 FAISS-based fast similarity retrieval
- 🤖 Powered by Google Gemini Large Language Model
- 💬 ChatGPT-style conversational interface (Gradio)
- 📑 Source citations included in responses
- 🖥️ Runs locally — no deployment required
- 🆓 Built entirely using free tools

---

## 🏗️ System Architecture

User Question  
→ Query Embedding  
→ Vector Search (FAISS)  
→ Relevant Context Retrieval  
→ Gemini LLM Generation  
→ Answer with Sources  

---

## 🧩 Technologies Used

- Python
- FAISS (Vector Database)
- Sentence Transformers (Embeddings)
- Google Gemini API (LLM)
- Gradio (User Interface)
- PyMuPDF (PDF Text Extraction)
- NumPy

---

## 📂 Project Structure


AI-Academic-Tutor-RAG/
│
├── data/pdfs/ # Place your academic PDFs here
├── build_index.py # Builds vector database from PDFs
├── app.py # Chat interface application
├── index.faiss # Generated vector index (after build)
├── chunks.pkl # Text chunks + metadata (after build)
├── requirements.txt
├── README.md
└── .gitignore # Optional but recommended


---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository


git clone https://github.com/yourusername/AI-Academic-Tutor-RAG.git

cd AI-Academic-Tutor-RAG


---

### 2️⃣ Install Dependencies


pip install -r requirements.txt


---

### 3️⃣ Add Academic Documents

Place your PDF files inside:


data/pdfs/


You can use any academic materials such as textbooks, lecture notes, or research papers.

⚠️ Ensure PDFs contain selectable text (not scanned images).

---

### 4️⃣ Build the Knowledge Base

Run the indexing script:


python build_index.py


This will generate:

- `index.faiss` → Vector database
- `chunks.pkl` → Text chunks with metadata

---

### 5️⃣ Configure Gemini API Key (Environment Variable)

This project reads the API key from an environment variable for security.

#### Windows (PowerShell)


setx GEMINI_API_KEY "YOUR_API_KEY"


Restart the terminal after running this command.

---

#### Linux / macOS


export GEMINI_API_KEY="YOUR_API_KEY"


---

### 6️⃣ Run the Application


python app.py


Open your browser and go to:


http://127.0.0.1:7860


---

## 💬 Example Questions

- What is artificial intelligence?
- Explain supervised learning.
- What is overfitting in machine learning?
- What is Python used for?
- Describe neural networks.

---

## 📌 Notes

- Answers are generated ONLY from the provided documents.
- If information is not available, the system will indicate that.
- Performance depends on the quality of input PDFs.
- API key is NOT stored in the repository.

---

## 🎯 Applications

- Academic assistance
- Research support
- Digital tutoring systems
- Knowledge base querying
- Educational tools

---

## 🔮 Future Improvements

- PDF upload interface
- Multi-domain knowledge support
- Conversation memory
- Web deployment
- Advanced citation formatting
- User authentication

---

## 👨‍💻 Author

Internship Project — AI Agent for Academic Q&A using RAG

---

## 📜 License

This project is created for educational purposes.