from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from app.database import get_db, cache
from app.models import ShortURL, ClickEvent
from app.schemas import ShortenRequest, ShortenResponse
from app.utils.shortener import make_code
import os

router = APIRouter()
BASE = os.getenv("BASE_URL", "http://localhost:8000")


@router.post("/shorten", response_model=ShortenResponse, status_code=201)
def shorten(payload: ShortenRequest, db: Session = Depends(get_db)):
    code = make_code()
    # collisions are astronomically rare at this length but still
    while db.query(ShortURL).filter_by(short_code=code).first():
        code = make_code()

    link = ShortURL(original_url=payload.url, short_code=code)
    db.add(link)
    db.commit()

    return {"short_url": f"{BASE}/{code}", "short_code": code}


@router.get("/{code}")
def redirect(code: str, request: Request, db: Session = Depends(get_db)):
    link = db.query(ShortURL).filter_by(short_code=code).first()
    if not link:
        raise HTTPException(status_code=404, detail="Link not found")

    ip = request.client.host if request.client else None
    db.add(ClickEvent(url_id=link.id, ip=ip))
    db.commit()

    cache.incr(f"clicks:{code}")

    return RedirectResponse(url=link.original_url, status_code=302)
