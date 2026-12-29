FROM python:3.13-slim
WORKDIR /srv
RUN pip install --no-cache-dir fastapi==0.170.1 uvicorn==0.58.0 "psycopg[binary]==3.3.11" httpx==0.29.0
COPY main.py finder.py bank.py ./
COPY static ./static
USER nobody
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log"]
