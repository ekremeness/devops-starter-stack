# 1. Asama (Builder): Bagimliliklari kur
FROM python:3.12-slim AS builder

WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# 2. Asama (Runtime): Kucuk ve guvenli final imaji
FROM python:3.12-slim

# DevSecOps pratigi: Root olmayan kullanici olustur
RUN useradd --create-home --shell /bin/bash appuser

WORKDIR /app
COPY --from=builder /install /usr/local
COPY main.py .

RUN chown -R appuser:appuser /app
USER appuser

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
