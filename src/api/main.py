from fastapi import FastAPI, UploadFile, File
import sys, os, shutil
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agents.review_agent import review_contract
from agents.negotiation_agent import generate_counterproposal
from agents.scope_monitor_agent import check_scope_drift
from agents.dispute_agent import compile_dispute
from pydantic import BaseModel
from reviews_routes import router as reviews_router
from export import router as export_router



app = FastAPI(title="FreelanceContractAgent API")
app.include_router(reviews_router)
app.include_router(export_router)

@app.post("/review")
async def review(file: UploadFile = File(...)):
    path = f"data/uploads/{file.filename}"
    os.makedirs("data/uploads", exist_ok=True)
    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    return {"results": review_contract(path)}

class NegotiationRequest(BaseModel):
    clause: str
    risk_type: str

@app.post("/negotiate")
async def negotiate(req: NegotiationRequest):
    return {"counterproposal": generate_counterproposal(req.clause, req.risk_type)}

class ScopeRequest(BaseModel):
    original: str
    new_request: str

@app.post("/scope-check")
async def scope_check(req: ScopeRequest):
    return check_scope_drift(req.original, req.new_request)

class DisputeRequest(BaseModel):
    contract_text: str
    emails: list[str]
    payments: list[str]
    deliverables: list[str]

@app.post("/dispute")
async def dispute(req: DisputeRequest):
    return {"report": compile_dispute(req.contract_text, req.emails, req.payments, req.deliverables)}

@app.get("/health")
async def health():
    return {"status": "ok"}