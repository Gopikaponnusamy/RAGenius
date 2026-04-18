# RAGenius – Mini ChatGPT with Advanced RAG Capabilities

## 🚀 Overview

RAGenius is an AI-powered conversational assistant inspired by ChatGPT, enhanced with Retrieval-Augmented Generation (RAG). It allows users to interact intelligently with documents, perform contextual Q&A, and generate human-like responses using Large Language Models (LLMs).

This project combines modern AI techniques such as vector search, embeddings, and document retrieval to deliver accurate and context-aware responses.

---

## ✨ Features

### 🤖 Core Chat Features

* Conversational AI similar to ChatGPT
* Context-aware responses
* Multi-turn conversation handling
* Fast and interactive UI

### 📂 File Upload & Processing

* Upload documents (PDF, TXT, DOCX)
* Extract and process text automatically
* Ask questions directly from uploaded files
* Context-based answering using document knowledge

### 🔍 Retrieval-Augmented Generation (RAG)

* Embedding-based document indexing
* Semantic search for relevant chunks
* Accurate answers grounded in user data
* Reduces hallucination in LLM responses

### 🧠 AI Capabilities

* Natural Language Understanding (NLU)
* Summarization of documents
* Question Answering (QA)
* Intelligent response generation

### 🎨 User Interface

* Clean and responsive design
* Chat-based interaction
* File upload interface
* Smooth user experience

---

## 🏗️ Tech Stack

### Frontend

* Streamlit / React (based on your implementation)
* HTML, CSS, JavaScript

### Backend

* Python
* Flask / Streamlit

### AI & ML

* Large Language Models (LLMs)
* Embeddings (OpenAI / Sentence Transformers)
* Vector Database (FAISS / ChromaDB)

### File Processing

* PyPDF / Docx / Text Parsers

---

## ⚙️ Workflow

## Step 1: User Input

* User enters a query or uploads a file

## Step 2: Document Processing

* File is converted into text
* Text is split into smaller chunks

## Step 3: Embedding Generation

* Each chunk is converted into vector embeddings

## Step 4: Vector Storage

* Embeddings are stored in a vector database

## Step 5: Query Processing

* User query is converted into embedding

## Step 6: Retrieval

* Relevant document chunks are retrieved using similarity search

## Step 7: Response Generation

* Retrieved data + user query is passed to LLM
* Final response is generated

---

## 📦 Installation

## Clone Repository

```bash
git clone https://github.com/gopikaponnusamy/ragenius.git
cd ragenius
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Application

```bash
streamlit run app.py
```

or

```bash
python app.py
```

---

## 📁 Project Structure

```
ragenius/
│
├── app.py
├── main.py
├── models/
├── utils/
├── file_processor.py
├── embeddings.py
├── vector_store.py
├── requirements.txt
│
├── static/
│   ├── style.css
│   ├── script.js
│
├── templates/
│   ├── index.html
│
└── README.md
```

---

##  Use Cases

* Document-based Question Answering
* Research Assistant
* AI Chatbot for Knowledge Bases
* Student Learning Assistant
* Business Document Analysis

---

## 🔐 Advantages

* Improves accuracy using RAG
* Reduces hallucination
* Works with custom data
* Scalable and flexible architecture




---




## 👩‍💻 Author

Developed by Gopika

---
