# Three-tier Application (frontend, backend, Postgres)

This repository contains a simple three-tier application used for coursework.
It includes:
- Frontend: static HTML served by nginx
- Backend: Python Flask app (served with gunicorn)
- Database: PostgreSQL initialized with a seed SQL script
- `docker-compose.yml` for local development
- `k8s/` manifests for optional Kubernetes deployment
- All Dockerfiles and configuration needed to build images

## Quick start (Docker Compose)

Requirements:
- Docker (Desktop or Engine)
- docker-compose (bundled with Docker Desktop)

From repository root:

```bash
docker-compose up --build
```

- Frontend: http://localhost:8080
- Backend API: http://localhost:5000/message

To stop and remove volumes:
```bash
docker-compose down -v
```

## Kubernetes (optional)
Build and push images to a registry (Docker Hub, GCR, etc.), then edit `k8s/` manifests to reference your images and apply:

```bash
kubectl apply -f k8s/
```

See `k8s/README-k8s.md` for more notes.

## Project structure
```
three-tier-app/
├── backend/
├── frontend/
├── db/
├── docker-compose.yml
├── k8s/
├── README.md
└── Exercise_Three-Tier_Application_with_Docker.pdf
```

## GitHub push (commands)
Replace `<username>` with your GitHub username when creating the remote.

```bash
git init
git add .
git commit -m "Initial commit: three-tier app with docker-compose and k8s manifests"
git branch -M main
git remote add origin https://github.com/douaasabha91-ops/three-tier-app.git
git push -u origin main
```

