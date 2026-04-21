# 🧠 pgvector Semantic Memory Store for Chatbots

This project implements a **long-term memory system for chatbots** using:

* 🐘 PostgreSQL
* 📦 pgvector (vector database extension)
* 🤖 OpenAI Embeddings

It allows a chatbot to **remember past conversations** and retrieve relevant context using **semantic search (cosine similarity)**.

---

## 🚀 Features

* ✅ Store conversations as vector embeddings
* ✅ Retrieve top-k similar memories
* ✅ Fast search using IVFFlat index
* ✅ Scalable memory for AI chatbots

---

## 📂 Project Structure

```bash
pgvector-memory/
│── main.py              # Core logic (store + retrieve memory)
│── requirements.txt     # Dependencies
│── README.md            # Documentation
```

---

## ⚙️ Installation

```bash
git clone https://github.com/summykumari567/pgvector-memory.git
cd pgvector-memory

pip install -r requirements.txt
```

---

## 🛠️ PostgreSQL Setup

Make sure PostgreSQL is installed and running.

Enable pgvector extension:

```sql
CREATE EXTENSION vector;
```

---

## 🔑 Environment Setup

Replace your OpenAI API key inside `main.py`:

```python
client = OpenAI(api_key="YOUR_API_KEY")
```

---

## ▶️ Run Project

```bash
python main.py
```

---

## 🧠 How It Works

1. Convert user message → embedding
2. Store in PostgreSQL (`memories` table)
3. On new query → generate embedding
4. Perform **cosine similarity search**
5. Retrieve top-k relevant past memories

---

## 🗄️ Database Schema

```sql
CREATE TABLE memories (
    id SERIAL PRIMARY KEY,
    user_id TEXT,
    content TEXT,
    embedding VECTOR(1536),
    ts TIMESTAMPTZ DEFAULT NOW()
);
```

---

## 🔍 Example Output

```bash
Top Memories:
- I love machine learning and AI.
- My favorite language is Python.
```

---

## 🔥 Real Use Cases

* 🤖 Chatbots with memory (like ChatGPT memory)
* 🛍️ Personalized recommendation systems
* 🧑‍💻 AI assistants that remember user preferences
* 📚 Context-aware Q&A systems

---

## 📦 Requirements

```txt
psycopg2-binary
pgvector
openai
numpy
```

---

## 📌 Future Improvements

* Add FastAPI backend
* Integrate with RAG pipeline
* Add user authentication
* Deploy with Docker

---

## 👩‍💻 Author

**Summy Kumari**
GitHub: https://github.com/summykumari567

---

## ⭐ Support

If you found this useful, give it a ⭐ on GitHub!
