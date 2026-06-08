FROM python:3.11-slim

WORKDIR /app

COPY metrics-exporter/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY metrics-exporter/app.py .

EXPOSE 8000

CMD ["python", "app.py"]
