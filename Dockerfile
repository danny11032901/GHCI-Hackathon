FROM python:3.10-slim

WORKDIR /app
COPY backend/ ./backend
COPY data/ ./data
COPY scripts/ ./scripts
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
