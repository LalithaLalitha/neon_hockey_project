FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Run migrations so SQLite has the auth tables for login/signup
RUN python manage.py migrate

# Expose port 8000 for Fly.io
EXPOSE 8000

# Run with Daphne (ASGI) for WebSockets + HTTP
CMD ["daphne", "-b", "0.0.0.0", "-p", "8000", "config.asgi:application"]