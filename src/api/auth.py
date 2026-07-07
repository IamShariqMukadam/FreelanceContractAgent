import os, requests
from fastapi import Header, HTTPException
from jose import jwt

_jwks_cache = None

def get_jwks():
    global _jwks_cache
    if not _jwks_cache:
        _jwks_cache = requests.get(os.environ["CLERK_JWKS_URL"]).json()
    return _jwks_cache

def verify_user(authorization: str = Header(...)):
    token = authorization.replace("Bearer ", "")
    try:
        jwks = get_jwks()
        header = jwt.get_unverified_header(token)
        key = next(k for k in jwks["keys"] if k["kid"] == header["kid"])
        payload = jwt.decode(token, key, algorithms=["RS256"], options={"verify_aud": False})
        return payload["sub"]  # Clerk user_id
    except Exception:
        raise HTTPException(401, "Invalid or expired session")