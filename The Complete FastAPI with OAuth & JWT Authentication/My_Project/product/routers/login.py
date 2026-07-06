from fastapi import APIRouter, Depends, status, HTTPException
from ..import schemas,database,models
from ..database import get_db
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from datetime import datetime, timedelta, timezone
from ..schemas import TokenData
from jose import jwt , JWTError
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

SECRET_KEY = "c9b687168d088c59edbf94fee460029bb91eec23ac04bad1efe8b1f3fb228f67"
ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 20


router = APIRouter()


pwd_context = CryptContext(schemes=['bcrypt'], deprecated="auto")
Oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def generate_token (data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes= ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

@router.post('/login')
def login(request: OAuth2PasswordRequestForm = Depends(), db: Session= Depends(get_db)):
    seller =db.query(models.Seller).filter(models.Seller.username == request.username).first()
    if not seller:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Username not found")
    if not pwd_context.verify(request.password, seller.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid Password")
    #Generate teh JWT Token
    access_token = generate_token(
        data = {'sub':seller.username}
    )
    return {"access_token":access_token, "token_type":"bearer"}


def get_current_user(token: str = Depends(Oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code= status.HTTP_401_UNAUTHORIZED,
        details="Invalid auth credentials",
        headers = {"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY,algorithms=[ALGORITHM])
        username:str = payload.get('sub')
        if username is None:
            raise credentials_exception
        token_data = TokenData(username=username)
        return token_data
    except JWTError:
        raise credentials_exception
    
    
    
    