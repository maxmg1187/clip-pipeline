FROM python:3.12-slim

RUN apt-get update && apt-get install -y \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY src/ .

RUN pip install watchdog requests --break-system-packages

CMD ["python3", "watcher.py"]
