import psycopg2
import numpy as np
from pgvector.psycopg2 import register_vector
from openai import OpenAI

# -----------------------------
# 1. OpenAI Client
# -----------------------------
client = OpenAI(api_key="YOUR_API_KEY")

# -----------------------------
# 2. PostgreSQL Connection
# -----------------------------
conn = psycopg2.connect(
    "postgresql://user:password@localhost:5432/chatbot"
)
register_vector(conn)

# -----------------------------
# 3. Setup Table + Index
# -----------------------------
with conn.cursor() as cur:
    cur.execute("""
    CREATE EXTENSION IF NOT EXISTS vector;

    CREATE TABLE IF NOT EXISTS memories (
        id SERIAL PRIMARY KEY,
        user_id TEXT,
        content TEXT,
        embedding VECTOR(1536),
        ts TIMESTAMPTZ DEFAULT NOW()
    );

    CREATE INDEX IF NOT EXISTS mem_ivf
    ON memories
    USING ivfflat (embedding vector_cosine_ops)
    WITH (lists = 100);
    """)
conn.commit()

# -----------------------------
# 4. Generate Embedding
# -----------------------------
def get_embedding(text):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding

# -----------------------------
# 5. Store Memory
# -----------------------------
def store_memory(user_id, text):
    emb = get_embedding(text)

    with conn.cursor() as cur:
        cur.execute(
            "INSERT INTO memories (user_id, content, embedding) VALUES (%s, %s, %s)",
            (user_id, text, emb)
        )
    conn.commit()

# -----------------------------
# 6. Retrieve Top-K Similar Memories
# -----------------------------
def retrieve_memories(user_id, query, k=5):
    query_emb = get_embedding(query)

    with conn.cursor() as cur:
        cur.execute("""
        SELECT content
        FROM memories
        WHERE user_id = %s
        ORDER BY embedding <=> %s
        LIMIT %s;
        """, (user_id, query_emb, k))

        results = cur.fetchall()

    return [r[0] for r in results]

# -----------------------------
# 7. Example Usage
# -----------------------------
if __name__ == "__main__":
    user_id = "user_1"

    # Store conversation
    store_memory(user_id, "I love machine learning and AI.")
    store_memory(user_id, "My favorite language is Python.")

    # Query similar memories
    query = "What do I like?"
    memories = retrieve_memories(user_id, query)

    print("\nTop Memories:")
    for m in memories:
        print("-", m)