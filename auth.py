from jose import jwt

SECRET_KEY = "MILITARY_SECRET"
ALGORITHM = "HS256"

def create_token(username: str, role: str):
    return jwt.encode(
        {"username": username, "role": role},
        SECRET_KEY,
        algorithm=ALGORITHM
    )

def decode_token(token: str):
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
