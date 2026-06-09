from fastapi import APIRouter, HTTPException, Request, status
from api.models.user import UserCreate, UserLogin, UserResponse, UserInDB, SocialAuthUser
from passlib.context import CryptContext
from bson import ObjectId
from datetime import datetime

router = APIRouter()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

@router.post("/register", response_model=dict, status_code=status.HTTP_201_CREATED)
async def register(request: Request, user: UserCreate):
    existing_user = await request.app.mongodb["users"].find_one({"email": user.email})
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    user_dict = {
        "email": user.email,
        "name": user.name,
        "hashed_password": get_password_hash(user.password),
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
        "is_active": True,
    }
    
    result = await request.app.mongodb["users"].insert_one(user_dict)
    created_user = await request.app.mongodb["users"].find_one({"_id": result.inserted_id})
    
    return {
        "user": {
            "id": str(created_user["_id"]),
            "email": created_user["email"],
            "name": created_user.get("name"),
        }
    }

@router.post("/login", response_model=dict)
async def login(request: Request, credentials: UserLogin):
    user = await request.app.mongodb["users"].find_one({"email": credentials.email})
    
    if not user or not user.get("hashed_password"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    
    if not verify_password(credentials.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    
    if not user.get("is_active", True):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is inactive"
        )
    
    return {
        "user": {
            "id": str(user["_id"]),
            "email": user["email"],
            "name": user.get("name"),
        }
    }

@router.post("/social", response_model=dict)
async def social_auth(request: Request, social_user: SocialAuthUser):
    user = await request.app.mongodb["users"].find_one({
        "email": social_user.email,
        "provider": social_user.provider,
    })
    
    if not user:
        user_dict = {
            "email": social_user.email,
            "name": social_user.name,
            "provider": social_user.provider,
            "providerId": social_user.providerId,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
            "is_active": True,
        }
        
        result = await request.app.mongodb["users"].insert_one(user_dict)
        user = await request.app.mongodb["users"].find_one({"_id": result.inserted_id})
    
    return {
        "user": {
            "id": str(user["_id"]),
            "email": user["email"],
            "name": user.get("name"),
        }
    }

@router.get("/me", response_model=UserResponse)
async def get_current_user(request: Request, user_id: str):
    if not ObjectId.is_valid(user_id):
        raise HTTPException(status_code=400, detail="Invalid user ID")
    
    user = await request.app.mongodb["users"].find_one({"_id": ObjectId(user_id)})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return UserResponse(
        id=str(user["_id"]),
        email=user["email"],
        name=user.get("name"),
        created_at=user["created_at"],
        is_active=user.get("is_active", True),
    )
