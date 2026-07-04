from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext

# -----------------------------
# Password Hashing Configuration
# -----------------------------
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

# -----------------------------
# JWT Configuration
# -----------------------------
SECRET_KEY = "your_secret_key_here"      # Change this in production
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


# ---------------------------------------------------
# Function: Hash Password
# ---------------------------------------------------
def hash_password(password: str):
    return pwd_context.hash(password)


# ---------------------------------------------------
# Function: Verify Password
# ---------------------------------------------------
def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)


# ---------------------------------------------------
# Function: Create JWT Access Token
# ---------------------------------------------------
def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return encoded_jwt