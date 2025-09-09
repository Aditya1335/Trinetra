FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
	PYTHONUNBUFFERED=1

# System deps and Tesseract OCR
RUN apt-get update && \
	apt-get install -y --no-install-recommends \
		tesseract-ocr \
		tesseract-ocr-eng \
		ca-certificates \
		build-essential \
		curl && \
	rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt ./
RUN pip install --upgrade pip setuptools wheel && \
	pip install -r requirements.txt

COPY . .

ENV FLASK_ENV=production \
	PYTHONPATH=.

# Render provides $PORT
CMD ["bash", "-lc", "gunicorn --bind 0.0.0.0:$PORT --workers 2 --timeout 120 app:app"]


