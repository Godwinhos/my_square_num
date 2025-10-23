FROM python:3.11.13-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "task1:app", "--host", "0.0.0.0", "--port", "8000"]
