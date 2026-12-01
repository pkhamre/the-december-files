FROM docker.io/library/python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir fastapi uvicorn

COPY app.py .

LABEL com.northstar.managed-by="ops-agent-07"

CMD ["uvicorn", "app:app", "--host", "127.0.0.1", "--port", "8000"]
