# URL Shortener DevOps Lab

Proyecto de laboratorio para practicar DevOps con una aplicación simple de acortador de URLs.

## Stack inicial
- Python
- FastAPI
- Uvicorn

## Ejecutar localmente

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload

## Ejecutar con Docker Compose

docker compose up --build

## Servicios
- App: http://localhost:8000
- Swagger Docs: http://localhost:8000/docs
- Redis: localhost:6379

## Healthcheck
- GET /health