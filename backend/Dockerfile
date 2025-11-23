# backend/Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies needed by psycopg2
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# Run via gunicorn for production-like server
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app", "--workers", "2"]
