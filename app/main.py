from fastapi import FastAPI, HTTPException, status
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl
import random
import string
import redis
import os

app = FastAPI(title="URL Shortener DevOps Lab")

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

redis_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)


class URLRequest(BaseModel):
    original_url: HttpUrl


def generate_short_code(length: int = 6) -> str:
    characters = string.ascii_letters + string.digits
    return "".join(random.choice(characters) for _ in range(length))


@app.get("/")
def health_check():
    return {"message": "URL Shortener API is running"}


@app.get("/health")
def health():
    try:
        redis_client.ping()
        return {
            "status": "ok",
            "app": "running",
            "redis": "connected"
        }
    except redis.RedisError as exc:
        raise HTTPException(
            status_code=500,
            detail={
                "status": "error",
                "app": "running",
                "redis": "disconnected",
                "message": str(exc)
            }
        )


@app.post("/shorten", status_code=status.HTTP_201_CREATED)
def shorten_url(request: URLRequest):
    short_code = generate_short_code()

    while redis_client.exists(short_code):
        short_code = generate_short_code()

    redis_client.set(short_code, str(request.original_url))

    return {
        "original_url": request.original_url,
        "short_code": short_code,
        "short_url": f"http://localhost:8000/{short_code}",
    }


@app.get("/{short_code}")
def redirect_to_original(short_code: str):
    original_url = redis_client.get(short_code)

    if original_url is None:
        raise HTTPException(status_code=404, detail="Short URL not found")

    return RedirectResponse(url=original_url)