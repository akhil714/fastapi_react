#from passlib.context import CryptContext
#pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
from fastapi import Depends,HTTPException,status
import hashlib
import os
from dotenv import load_dotenv
from datetime import datetime,timedelta
from jose import JWTError,jwt
from fastapi.security import OAuth2PasswordBearer
from .Database import get_db
from . import models
from sqlalchemy.orm import Session

oauth2_scheme = OAuth2PasswordBearer(tokenUrl='login')

def hash_password(password: str) -> str:
    # Encode the password to bytes, then hash it
    hashed = hashlib.sha256(password.encode('utf-8')).hexdigest()
    return hashed

def verify(plain_password:str, hashed_password: str) -> bool:
    return hash_password(plain_password) == hashed_password

#token generation

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM =os.getenv("ALGORITHM")
ACCESS_TOKEN_EXP_MIN = int(os.getenv("ACCESS_TOKEN_EXP_MIN"))

def access_token(data: dict):
    for_encoding = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXP_MIN)
    for_encoding.update({"exp":expire})
    encoded_data = jwt.encode(for_encoding,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_data

def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None


def get_current_user(token: str = Depends(oauth2_scheme),db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    payload = verify_token(token)
    if payload is None:
        raise credentials_exception

    email: str = payload.get("sub")
    if email is None:
        raise credentials_exception

    user = db.query(models.User).filter(models.User.email == email).first()
    if user is None:
        raise credentials_exception

    return user