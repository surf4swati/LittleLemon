FROM python:3.11-slim

# System deps for mysqlclient
RUN apt-get update && apt-get install -y --no-install-recommends     build-essential default-libmysqlclient-dev pkg-config     && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONDONTWRITEBYTECODE=1     PYTHONUNBUFFERED=1

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
