from fastapi import FastAPI, HTTPException, status
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl
import random
import string

app = FastAPI(title="URL Shortener DevOps Lab")

url_store: dict[str, str] = {}


class URLRequest(BaseModel):
    original_url: HttpUrl


def generate_short_code(length: int = 6) -> str:
    characters = string.ascii_letters + string.digits
    return "".join(random.choice(characters) for _ in range(length))


@app.get("/")
def health_check():
    return {"message": "URL Shortener API is running"}


@app.post("/shorten", status_code=status.HTTP_201_CREATED)
def shorten_url(request: URLRequest):
    short_code = generate_short_code()

    while short_code in url_store:
        short_code = generate_short_code()

    url_store[short_code] = str(request.original_url)

    return {
        "original_url": request.original_url,
        "short_code": short_code,
        "short_url": f"http://localhost:8000/{short_code}",
    }


@app.get("/{short_code}")
def redirect_to_original(short_code: str):
    original_url = url_store.get(short_code)

    if original_url is None:
        raise HTTPException(status_code=404, detail="Short URL not found")

    return RedirectResponse(url=original_url)