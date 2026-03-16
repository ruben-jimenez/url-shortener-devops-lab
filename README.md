# URL Shortener DevOps Lab

A small DevOps practice project that demonstrates how to build, containerize, test, and run a microservice application.

This repository is designed as a hands-on DevOps learning lab and includes a complete workflow from application development to containerized deployment.

---

## Project Overview

The application is a simple **URL Shortener API** built with FastAPI.

Users can submit a long URL and receive a short code that redirects to the original URL.

The project gradually evolves to include real DevOps practices such as containerization, service orchestration, automated testing, and CI pipelines.

---

## Tech Stack

- **Python**
- **FastAPI**
- **Redis**
- **Docker**
- **Docker Compose**
- **Pytest**
- **GitHub Actions**

---

## Architecture


User
↓
FastAPI Application
↓
Redis Database


The FastAPI service handles URL creation and redirection while Redis stores the URL mappings.

---

## Features

- URL shortening API
- FastAPI interactive documentation
- Redis-backed storage
- Docker containerization
- Docker Compose multi-service setup
- Automated tests using Pytest
- Continuous Integration with GitHub Actions

---

## Running the Application Locally

### 1. Clone the repository


git clone Repo

cd url-shortener-devops-lab


---

### 2. Run with Docker Compose


docker compose up --build


Services will start:

| Service | URL |
|------|------|
| API | http://localhost:8000 |
| Swagger Docs | http://localhost:8000/docs |
| Redis | localhost:6379 |

---

## API Endpoints

### Health Check


GET /health


Example response:

```json
{
  "status": "ok",
  "app": "running",
  "redis": "connected"
}
```

Create Short URL
POST /shorten

Example request:

```json
{
  "original_url": "https://example.com"
}
```

Example response:

```json
{
  "original_url": "https://example.com",
  "short_code": "abc123",
  "short_url": "http://localhost:8000/abc123"
}
```
Redirect
GET /{short_code}

Redirects to the original URL.

Running Tests
python -m pytest
Continuous Integration

This project includes a GitHub Actions CI pipeline that automatically:

Installs dependencies

Runs automated tests

The pipeline runs on every push to the main branch.

Future Improvements

Possible extensions for this project:

Docker image build in CI

Push image to container registry

Kubernetes deployment

Monitoring with Prometheus and Grafana

Load testing

Purpose of This Project

This repository is meant to simulate a real DevOps workflow and serve as a learning environment for:

containerization

service orchestration

CI/CD

infrastructure automation