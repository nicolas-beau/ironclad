FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY ironclad/ ironclad/
COPY config/ config/
CMD ["python", "-m", "ironclad.main", "build", "--source", "/workspace"]
