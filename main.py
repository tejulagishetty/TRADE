from fastapi import FastAPI, Depends, HTTPException, Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi.responses import PlainTextResponse

from app.auth import verify_token
from app.services.search import fetch_sector_news
from app.services.gemini import analyze_sector
from app.services.report import generate_markdown

app = FastAPI(title="Trade Opportunities API")

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return PlainTextResponse("Rate limit exceeded", status_code=429)

ALLOWED_SECTORS = {
    "pharmaceuticals",
    "technology",
    "agriculture",
    "energy",
    "banking"
}

@app.get("/analyze/{sector}")
@limiter.limit("5/minute")
def analyze(
    sector: str,
    request: Request,
    user=Depends(verify_token)
):
    sector = sector.lower().strip()

    if sector not in ALLOWED_SECTORS:
        raise HTTPException(status_code=400, detail="Unsupported sector")

    try:
        news = fetch_sector_news(sector)
        analysis = analyze_sector(sector, news)
        report = generate_markdown(sector, analysis)
        return {"report": report}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
