from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
import random
import string

app = FastAPI()

# Almacenamiento temporal en memoria
url_store = {}


class URLRequest(BaseModel):
    original_url: str


def generate_short_code(length: int = 6) -> str:
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))


@app.get("/")
def read_root():
    return {"message": "URL Shortener API is running"}


@app.post("/shorten")
def shorten_url(request: URLRequest):
    short_code = generate_short_code()

    while short_code in url_store:
        short_code = generate_short_code()

    url_store[short_code] = request.original_url

    return {
        "original_url": request.original_url,
        "short_code": short_code,
        "short_url": f"http://localhost:8000/{short_code}"
    }


@app.get("/{short_code}")
def redirect_to_original(short_code: str):
    original_url = url_store.get(short_code)

    if not original_url:
        raise HTTPException(status_code=404, detail="Short URL not found")

    return RedirectResponse(url=original_url)