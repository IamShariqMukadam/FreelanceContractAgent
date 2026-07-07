from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from datetime import datetime, timezone
from db import db
from auth import verify_user

router = APIRouter()

class SaveReviewRequest(BaseModel):
    filename: str
    results: list

@router.post("/reviews")
def save_review(req: SaveReviewRequest, user_id: str = Depends(verify_user)):
    usage = db.table("usage_limits").select("*").eq("user_id", user_id).execute().data
    count = usage[0]["reviews_this_month"] if usage else 0
    if count >= 5:
        raise HTTPException(403, "Free tier limit reached (5 reviews/month)")

    high_risk = sum(1 for r in req.results if r["risk"]["risk_level"] == "High")
    db.table("reviews").insert({
        "user_id": user_id, "filename": req.filename,
        "clause_count": len(req.results), "high_risk_count": high_risk,
        "results": req.results
    }).execute()

    if usage:
        db.table("usage_limits").update({"reviews_this_month": count + 1}).eq("user_id", user_id).execute()
    else:
        db.table("usage_limits").insert({"user_id": user_id, "reviews_this_month": 1}).execute()
    return {"status": "saved"}

@router.get("/reviews")
def list_reviews(user_id: str = Depends(verify_user)):
    res = db.table("reviews").select("*").eq("user_id", user_id).order("created_at", desc=True).execute()
    return res.data

@router.get("/reviews/{review_id}")
def get_review(review_id: str, user_id: str = Depends(verify_user)):
    res = db.table("reviews").select("*").eq("id", review_id).eq("user_id", user_id).execute()
    if not res.data:
        raise HTTPException(404, "Not found")
    return res.data[0]

@router.get("/usage")
def get_usage(user_id: str = Depends(verify_user)):
    res = db.table("usage_limits").select("*").eq("user_id", user_id).execute().data
    count = res[0]["reviews_this_month"] if res else 0
    return {"used": count, "limit": 5}