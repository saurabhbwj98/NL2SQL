from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy import text
from database import get_db, engine, Base
from ai import generate_sql_query
import os
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()


# Create tables if not exist (for simple demo)
Base.metadata.create_all(bind=engine)


app = FastAPI(title="NL2SQL Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Frontend dev server
        "http://127.0.0.1:5173"   # Some browsers resolve like this
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QueryRequest(BaseModel):
    prompt: str
    schema: str | None = None


@app.get("/")
def root():
    return {"message": "NL2SQL Assistant running"}


@app.post("/query")
def run_query(req: QueryRequest, db=Depends(get_db)):
    print("🟢 /query called with:", req.dict())

    schema_info = req.schema or (
        "customers(id,name,city,email), orders(id,customer_id,order_date,total)"
    )

    # 1️⃣ Generate SQL using LLM
    try:
        print("🧠 Generating SQL for prompt:", req.prompt)
        sql = generate_sql_query(req.prompt, schema_info)
        print("✅ SQL generated:", sql)
    except Exception as e:
        print("❌ LLM Error:", str(e))
        raise HTTPException(status_code=500, detail=f"LLM error: {e}")

    # 2️⃣ Safety check
    if not sql.strip().lower().lstrip().startswith("select"):
        print("⚠️ Non-select query detected:", sql)
        raise HTTPException(status_code=400, detail="Only SELECT queries are allowed.")

    # 3️⃣ Execute SQL
    try:
        print("📦 Executing SQL on DB...")
        result = db.execute(text(sql))
        rows = [dict(r._mapping) for r in result]
        print("✅ Query executed successfully. Rows:", len(rows))
        return {"sql": sql, "rows": rows}
    except Exception as e:
        print("❌ SQL Execution Error:", str(e))
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=400, detail=f"SQL execution error: {e}")
