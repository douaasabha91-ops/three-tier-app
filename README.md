# Three-tier Application with Docker (and Optional Cloud Deployment)

## Overview
Simple three-tier demo:
- Frontend: static HTML served by nginx
- Backend: Flask API (GET /message) reading from PostgreSQL
- Database: PostgreSQL initialized with one message

## Local (Docker Compose)
Requirements: Docker & Docker Compose

1. Build & run:
   ```bash
   docker-compose up --build
