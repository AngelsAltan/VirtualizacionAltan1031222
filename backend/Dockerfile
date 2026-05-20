FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt && pip show gunicorn

COPY . .

EXPOSE 5000

CMD ["python", "-m", "gunicorn", "--config", "gunicorn.conf.py", "app:app"]