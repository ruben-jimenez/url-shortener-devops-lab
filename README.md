# URL Shortener DevOps Lab

Proyecto de laboratorio para practicar DevOps con una aplicación simple de acortador de URLs.

## Stack inicial
- Python
- FastAPI
- Uvicorn

## Ejecutar localmente

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload