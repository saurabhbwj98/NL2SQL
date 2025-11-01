import os
import requests

# GROQ API Configuration
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_API_KEY = os.getenv("OPENAI_API_KEY")


def generate_sql_query(prompt, schema_info):
    """
    Generate clean SQL query using Groq LLM API.
    Ensures only valid SQL is returned (no explanations).
    """
    print("🧠 Generating SQL for prompt:", prompt)

    if not GROQ_API_KEY:
        raise ValueError("❌ Missing GROQ_API_KEY. Please set it in your .env file.")

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "llama-3.3-70b-versatile",  # ✅ updated model
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a helpful AI that converts natural language to SQL queries. "
                    "Output ONLY the SQL query, nothing else — no markdown, no ```sql fences, no explanations. "
                    f"Database schema: {schema_info}"
                )
            },
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2
    }

    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()
        sql = data["choices"][0]["message"]["content"].strip()

        # Clean SQL if wrapped in ``` blocks
        if "```" in sql:
            sql = sql.split("```sql")[-1].split("```")[0].strip()

        print("✅ Clean SQL extracted:", sql)
        return sql

    except requests.exceptions.HTTPError as e:
        print("❌ LLM HTTP Error:", e.response.text)
        raise
    except Exception as e:
        print("❌ LLM Error:", e)
        raise
