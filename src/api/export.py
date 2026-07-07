from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import Response
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from db import db
from auth import verify_user
import io

router = APIRouter()

@router.get("/reviews/{review_id}/export")
def export_pdf(review_id: str, token: str, request: Request):
    user_id = verify_user(authorization=f"Bearer {token}")
    res = db.table("reviews").select("*").eq("id", review_id).eq("user_id", user_id).execute()
    if not res.data:
        raise HTTPException(404, "Not found")
    review = res.data[0]

    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=letter)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, 750, f"Contract Review: {review['filename']}")
    c.setFont("Helvetica", 10)
    y = 720
    for r in review["results"]:
        clause = r["clause"][:90]
        risk = r["risk"]["risk_level"]
        c.drawString(50, y, f"[{risk}] {clause}")
        y -= 20
        if y < 50:
            c.showPage()
            y = 750
    c.save()
    buf.seek(0)
    return Response(buf.read(), media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=review_{review_id}.pdf"})