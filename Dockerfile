FROM python:3.10-slim

# Install ffmpeg for yt-dlp video merging
RUN apt-get update && \
    apt-get install -y ffmpeg && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY server.py app.js index.html styles.css ./

# Expose port (Render sets PORT environment variable dynamically)
ENV PORT=8000
EXPOSE 8000

CMD ["python", "server.py"]
