# 🚀 RAG-Based Customer Support Assistant

## 📌 Overview
This project is a **Retrieval-Augmented Generation (RAG)** based Customer Support Assistant designed to answer user queries using a **PDF knowledge base**.

Instead of generating generic responses, the system retrieves relevant information from documents and produces accurate, context-aware answers.

It also includes a **Human-in-the-Loop (HITL)** mechanism to handle uncertain or unsupported queries.

## 🎯 Key Features
- 📄 PDF-based knowledge ingestion  
- ✂️ Intelligent text chunking  
- 🧠 Embedding & semantic search using ChromaDB  
- 🔍 Context-aware retrieval  
- 🤖 LLM-powered answer generation (Groq)  
- 🔁 LangGraph-based workflow orchestration  
- ⚠️ Conditional routing (answer vs escalation)  
- 👨‍💻 Human-in-the-Loop (HITL) support  

## 🏗️ System Architecture
```
User Query
↓
Retriever (ChromaDB)
↓
Relevant Context
↓
LLM (Groq)
↓
LangGraph Workflow
↓
Answer / HITL Escalation
```

## 📂 Project Structure
```
rag-customer-support/
│
├── api/ # Entry point (CLI app)
├── ingestion/ # PDF loading & chunking
├── vectorstore/ # ChromaDB storage
├── retrieval/ # Document retrieval logic
├── llm/ # LLM response generation
├── graph/ # LangGraph workflow
├── routing/ # Decision logic
├── hitl/ # Human escalation
├── docs/ # HLD, LLD, Technical PDFs
├── data/ # Sample PDF
├── .env # API keys (ignored)
├── requirements.txt
└── README.md
```

## ⚙️ Tech Stack
- Python  
- LangChain  
- LangGraph  
- ChromaDB  
- Groq API (LLM)  
- Pypdf / ReportLab  

## 🚀 Setup Instructions

### 1. Clone the repository
```bash
git clone git@github.com:sathvika139/RAG_Customer_Support_project.git
cd rag-customer-support
```
### 2. Create virtual environment
```
python3 -m venv venv
source venv/bin/activate
```
### 3. Install dependencies
```
pip install -r requirements.txt
```
### 4. Add API key
Create .env file:
```
GROQ_API_KEY=your_api_key_here
```
### 5. Run the project
```
python -m api.app
```
### sample queries
```
refund policy
track order
damaged product
```
### ⚠️ HITL Example
```what is product price```

Output: ```[HUMAN SUPPORT REQUIRED] ```

### 🧠 How It Works
1. PDF is loaded and split into chunks
2. Chunks are converted into embeddings
3. Stored in ChromaDB
4. User query → similarity search
5. Relevant context retrieved
6. LLM generates answer
7. Routing decides:
   1.  Answer
   2.   OR escalate to human

### 🚧 Future Enhancements
- Multi-document support
- Web UI integration
- Chat history memory
- Feedback loop for learning
- Deployment

### ⭐ Conclusion

This project demonstrates how combining retrieval + generation + workflow orchestration can build intelligent and reliable AI systems for customer support.
