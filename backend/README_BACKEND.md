# Backend quick run

1. Copy .env.example to .env and set DATABASE_URL and OPENAI_API_KEY
2. Create virtual env and install requirements:
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
3. Run dev server:
   uvicorn main:app --reload
4. Use /docs to test POST /query
