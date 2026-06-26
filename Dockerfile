FROM python:3.11-slim
WORKDIR /app
RUN pip install --no-cache-dir docker fastapi uvicorn
COPY app.py .
EXPOSE 345
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "345"]