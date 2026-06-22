# database.py — handles all pgvector DB connections
import asyncpg
import os
from dotenv import load_dotenv

load_dotenv()

# Connection pool — reused across requests, not created per-call
async def get_connection():
    return await asyncpg.connect(os.getenv("SUPABASE_DB_URL"))

# Create the documents table with a vector column on first run
async def init_db():
    conn = await get_connection()
    await conn.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id BIGSERIAL PRIMARY KEY,
            content TEXT NOT NULL,
            embedding vector(1536),  -- 1536 = OpenAI ada-002 dimensions
            metadata JSONB
        );
    """)
    await conn.close()
    print("Database initialised — documents table ready")