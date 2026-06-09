from fastapi import APIRouter, HTTPException, Request
from typing import List
from pydantic import BaseModel, Field
from bson import ObjectId

router = APIRouter()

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

class ItemModel(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    name: str
    description: str | None = None
    category: str | None = None

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class ItemCreate(BaseModel):
    name: str
    description: str | None = None
    category: str | None = None

@router.get("/", response_model=List[ItemModel])
async def list_items(request: Request):
    items = []
    async for item in request.app.mongodb["items"].find():
        items.append(ItemModel(**item))
    return items

@router.post("/", response_model=ItemModel, status_code=201)
async def create_item(request: Request, item: ItemCreate):
    item_dict = item.model_dump()
    result = await request.app.mongodb["items"].insert_one(item_dict)
    created_item = await request.app.mongodb["items"].find_one({"_id": result.inserted_id})
    return ItemModel(**created_item)

@router.get("/{item_id}", response_model=ItemModel)
async def get_item(request: Request, item_id: str):
    if not ObjectId.is_valid(item_id):
        raise HTTPException(status_code=400, detail="Invalid item ID")
    
    item = await request.app.mongodb["items"].find_one({"_id": ObjectId(item_id)})
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return ItemModel(**item)

@router.delete("/{item_id}", status_code=204)
async def delete_item(request: Request, item_id: str):
    if not ObjectId.is_valid(item_id):
        raise HTTPException(status_code=400, detail="Invalid item ID")
    
    result = await request.app.mongodb["items"].delete_one({"_id": ObjectId(item_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Item not found")
