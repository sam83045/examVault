# Use a minimal Python image as the base for the backend service
FROM python:3.11-slim

# Set environment variables for non-interactive commands
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set the working directory in the container
WORKDIR /app

# Install necessary system dependencies (We need Tesseract and dependencies for psycopg2/Pillow)
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        libpq-dev \
        tesseract-ocr \
        libtesseract-dev \
        libjpeg-dev \
        zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy the requirements file and install dependencies
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . /app

# Command to run the application (FastAPI server)
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
