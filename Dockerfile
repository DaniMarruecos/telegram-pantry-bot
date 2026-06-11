FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN sed '/^# Desarrollo/,$d' requirements.txt > requirements-runtime.txt \
    && pip install --no-cache-dir -r requirements-runtime.txt

COPY src/ src/

CMD ["python", "-m", "src.bot"]
