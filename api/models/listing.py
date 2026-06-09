from pydantic import BaseModel, Field
from bson import ObjectId
from typing import Optional, List
from datetime import datetime
from enum import Enum

class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid objectid")
        return ObjectId(v)

    @classmethod
    def __get_pydantic_json_schema__(cls, field_schema):
        field_schema.update(type="string")

class Category(str, Enum):
    COMICS = "comics"
    POSTERS = "posters"
    TOYS = "toys"
    TRADING_CARDS = "trading_cards"
    GAME_CARDS = "game_cards"
    OTHER = "other"

class Condition(str, Enum):
    MINT = "mint"
    NEAR_MINT = "near_mint"
    EXCELLENT = "excellent"
    VERY_GOOD = "very_good"
    GOOD = "good"
    FAIR = "fair"
    POOR = "poor"

class ListingStatus(str, Enum):
    ACTIVE = "active"
    SOLD = "sold"
    PENDING = "pending"
    CANCELLED = "cancelled"

class ListingBase(BaseModel):
    title: str
    description: Optional[str] = None
    category: Category
    condition: Condition
    price: float
    quantity: int = 1
    images: List[str] = []
    tags: List[str] = []

class ListingCreate(ListingBase):
    pass

class ListingUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[Category] = None
    condition: Optional[Condition] = None
    price: Optional[float] = None
    quantity: Optional[int] = None
    images: Optional[List[str]] = None
    tags: Optional[List[str]] = None
    status: Optional[ListingStatus] = None

class ListingInDB(ListingBase):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    seller_id: str
    seller_name: Optional[str] = None
    status: ListingStatus = ListingStatus.ACTIVE
    views: int = 0
    favorites: int = 0
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class ListingResponse(BaseModel):
    id: str
    title: str
    description: Optional[str]
    category: Category
    condition: Condition
    price: float
    quantity: int
    images: List[str]
    tags: List[str]
    seller_id: str
    seller_name: Optional[str]
    status: ListingStatus
    views: int
    favorites: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
