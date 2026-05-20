# 🤖 RAG Pipeline — LangChain + Mistral AI + ChromaDB

A Retrieval-Augmented Generation (RAG) pipeline that answers questions from PDF documents using LangChain, Mistral AI, and ChromaDB as the vector database.

## 🚀 Features
- Loads and processes PDF documents automatically
- Splits documents into chunks for better context retrieval
- Generates embeddings using Mistral AI
- Stores and retrieves vectors using ChromaDB
- Uses MMR (Maximal Marginal Relevance) for diverse and accurate retrieval
- Answers questions strictly from the provided document context

## 🛠️ Tech Stack
- **Language:** Python
- **LLM:** Mistral AI (mistral-small-2506)
- **Framework:** LangChain
- **Vector Database:** ChromaDB
- **Embeddings:** Mistral AI Embeddings (mistral-embed)
- **PDF Loader:** PyPDFLoader

## ⚙️ Setup & Run

1. Clone the repository
```
git clone https://github.com/sohamsarkar0666-rgb/rag-pipeline-langchain-mistral.git
```

2. Install dependencies
```
pip install -r requirements.txt
```

3. Create a `.env` file and add your Mistral API key
```
MISTRAL_API_KEY=your_api_key_here
```

4. Run the pipeline
```
python main.py
```

5. Ask your questions! Type `0` to exit.

## 💡 How It Works

```
PDF Document
     ↓
Document Loader (PyPDFLoader)
     ↓
Text Splitter (chunk_size=1000, overlap=200)
     ↓
Mistral Embeddings
     ↓
ChromaDB Vector Store
     ↓
MMR Retriever (top 4 chunks)
     ↓
Mistral LLM (mistral-small-2506)
     ↓
Answer
```

## 📁 Project Structure
```
RAG/
├── main.py              # Main RAG pipeline
├── documents/
│   ├── AI_is_pleatues_now.pdf        # Research paper on AI plateaus
│   ├── Fundamentals_of_deep_learnings.pdf
│   └── paper.txt
└── .env                 # API keys (not pushed to GitHub)
```

## 📄 Research Papers Included
- **AI is Plateauing Now** — Research paper on the current limitations of AI scaling
- **Fundamentals of Deep Learning** — Core deep learning concepts

## 🙋‍♂️ Author
**Soham Sarkar** — AI & ML Enthusiast  
[GitHub](https://github.com/sohamsarkar0666-rgb)
