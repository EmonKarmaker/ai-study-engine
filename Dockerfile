# =============================================================================
# Dockerfile - AI Study Engine
# =============================================================================
# Docker configuration for deploying on Render.com
#
# Build:  docker build -t ai-study-engine .
# Run:    docker run -p 8501:8501 -e GROQ_API_KEY=xxx ai-study-engine
# =============================================================================

# Base image - Python 3.11.9 slim (smaller size)
FROM python:3.11.9-slim

# Set working directory
WORKDIR /app

# Copy requirements first (for Docker layer caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy all application files
COPY . .

# Expose port (Render uses PORT env variable)
EXPOSE 10000

# Set default port
ENV PORT=10000

# Start command
CMD streamlit run app.py --server.port=${PORT:-10000} --server.address=0.0.0.0 --server.headless=true
