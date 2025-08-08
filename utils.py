#some commmon fields represent here 


from matplotlib.pyplot import jet
from passlib.context import CryptContext # type: ignore
from datetime import datetime,timedelta
from jose import JWTError
pwd_context=CryptContext(schemes=['bcrypt'],deprecated="auto")
SECRET_KEY="varsh.a050"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=60

def hash_password(password:str):
    return pwd_context.hash(password)
#used to verify password
def verify_password(plain_pass,hash_pass):
    return pwd_context.verify(plain_pass,hash_pass)
def create_access_token(data:dict,expires_delta:timedelta=None):
    to_encode=data.copy()
    expire=datetime.utcnow()+(expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp":expire})
    return jet.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)