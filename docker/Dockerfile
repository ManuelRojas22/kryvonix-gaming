# syntax=docker/dockerfile:1
FROM python:3.14-slim

# Prevent Python from writing .pyc files and buffer stdout/stderr
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DJANGO_SETTINGS_MODULE=vexor.settings.development \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# System dependencies for Pillow, psycopg2, and build tools
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    libjpeg-dev \
    zlib1g-dev \
    libwebp-dev \
    curl \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Node.js for Tailwind CSS compilation
RUN curl -fsSL https://deb.nodesource.com/setup_20.x | bash - && \
    apt-get install -y --no-install-recommends nodejs && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python dependencies first (better layer caching)
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy the rest of the application
COPY . .

# Install Node dependencies and compile Tailwind CSS
RUN npm install && npm run build

# Create a non-root user
RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

# Expose Django port
EXPOSE 8000

# Collect static files (WhiteNoise will serve them)
RUN python manage.py collectstatic --noinput --clear || true

# Start the application
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
