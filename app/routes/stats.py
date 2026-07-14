from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db, cache
from app.models import ShortURL, ClickEvent
from app.schemas import StatsResponse

router = APIRouter(prefix="/stats")


@router.get("/{code}", response_model=StatsResponse)
def get_stats(code: str, db: Session = Depends(get_db)):
    link = db.query(ShortURL).filter_by(short_code=code).first()
    if not link:
        raise HTTPException(status_code=404, detail="Link not found")

    cached = cache.get(f"clicks:{code}")
    if cached:
        total = int(cached)
    else:
        # count in DB instead of loading all rows into memory
        total = db.query(func.count(ClickEvent.id)).filter_by(url_id=link.id).scalar() or 0

    return {
        "original_url": link.original_url,
        "short_code": code,
        "total_clicks": total,
        "created_at": link.created_at,
    }
