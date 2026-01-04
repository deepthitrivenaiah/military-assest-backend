from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from auth import decode_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def require_role(roles: list):
    def checker(token: str = Depends(oauth2_scheme)):
        payload = decode_token(token)
        if payload["role"] not in roles:
            raise HTTPException(status_code=403, detail="Access Denied")
        return payload
    return checker
