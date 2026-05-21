# 🎮 Gaming Clip Pipeline

An automated media processing pipeline that detects, compresses, and organizes gaming clips — running on a self-hosted Kubernetes cluster.

## What it does

When a new clip is saved by SteelSeries GG, the pipeline automatically:
- Detects the new file within 5 seconds
- Waits for the recording to finish
- Compresses it by ~80% using ffmpeg (H.264/libx264)
- Organizes it by game and date
- Deletes the raw original
- Makes it available in a self-hosted Jellyfin media server

## Tech Stack

- **Python** — file watcher and processing pipeline
- **ffmpeg** — video compression
- **Docker** — containerization
- **Kubernetes (k3s)** — container orchestration
- **Jellyfin** — self-hosted media server
- **WSL2 (Ubuntu)** — Linux environment on Windows

## Architecture

[screenshot of architecture diagram here]

## Project Structure

\`\`\`
clip-pipeline/
├── src/
│   ├── watcher.py       # detects new clips
│   └── processor.py     # compresses and organizes
└── k8s/
    ├── watcher.yaml     # kubernetes deployment
    └── jellyfin.yaml    # kubernetes deployment + service
\`\`\`

## How to run

### Prerequisites
- WSL2 with Ubuntu
- Docker Desktop
- k3s

### Setup

\`\`\`bash
# build and import the image
docker build -t clip-pipeline:latest .
docker save clip-pipeline:latest | sudo k3s ctr images import -

# deploy to kubernetes
kubectl apply -f k8s/watcher.yaml
kubectl apply -f k8s/jellyfin.yaml

# access jellyfin
kubectl port-forward service/jellyfin 8096:8096
\`\`\`

Then open http://localhost:8096

## What I learned

- Setting up a local Kubernetes cluster with k3s on WSL2
- Containerizing Python applications with Docker
- Writing Kubernetes Deployments, Services, and Volumes
- Video processing with ffmpeg
- Designing an event-driven automation pipeline
- Debugging containers with kubectl logs and kubectl exec
