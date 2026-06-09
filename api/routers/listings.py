from fastapi import APIRouter, HTTPException, Request, Query, status
from api.models.listing import (
    ListingCreate,
    ListingUpdate,
    ListingResponse,
    ListingInDB,
    ListingStatus,
    Category,
)
from bson import ObjectId
from typing import List, Optional
from datetime import datetime

router = APIRouter()

@router.get("/", response_model=List[ListingResponse])
async def list_listings(
    request: Request,
    category: Optional[Category] = None,
    status: Optional[ListingStatus] = Query(default=ListingStatus.ACTIVE),
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    search: Optional[str] = None,
    skip: int = 0,
    limit: int = 20,
):
    query = {}
    
    if category:
        query["category"] = category
    
    if status:
        query["status"] = status
    
    if min_price is not None or max_price is not None:
        query["price"] = {}
        if min_price is not None:
            query["price"]["$gte"] = min_price
        if max_price is not None:
            query["price"]["$lte"] = max_price
    
    if search:
        query["$or"] = [
            {"title": {"$regex": search, "$options": "i"}},
            {"description": {"$regex": search, "$options": "i"}},
            {"tags": {"$in": [search]}},
        ]
    
    listings = []
    cursor = request.app.mongodb["listings"].find(query).skip(skip).limit(limit).sort("created_at", -1)
    
    async for listing in cursor:
        listings.append(
            ListingResponse(
                id=str(listing["_id"]),
                title=listing["title"],
                description=listing.get("description"),
                category=listing["category"],
                condition=listing["condition"],
                price=listing["price"],
                quantity=listing["quantity"],
                images=listing.get("images", []),
                tags=listing.get("tags", []),
                seller_id=listing["seller_id"],
                seller_name=listing.get("seller_name"),
                status=listing["status"],
                views=listing.get("views", 0),
                favorites=listing.get("favorites", 0),
                created_at=listing["created_at"],
                updated_at=listing["updated_at"],
            )
        )
    
    return listings

@router.post("/", response_model=ListingResponse, status_code=status.HTTP_201_CREATED)
async def create_listing(request: Request, listing: ListingCreate, user_id: str):
    if not ObjectId.is_valid(user_id):
        raise HTTPException(status_code=400, detail="Invalid user ID")
    
    user = await request.app.mongodb["users"].find_one({"_id": ObjectId(user_id)})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    listing_dict = listing.model_dump()
    listing_dict["seller_id"] = user_id
    listing_dict["seller_name"] = user.get("name")
    listing_dict["status"] = ListingStatus.ACTIVE
    listing_dict["views"] = 0
    listing_dict["favorites"] = 0
    listing_dict["created_at"] = datetime.utcnow()
    listing_dict["updated_at"] = datetime.utcnow()
    
    result = await request.app.mongodb["listings"].insert_one(listing_dict)
    created_listing = await request.app.mongodb["listings"].find_one({"_id": result.inserted_id})
    
    return ListingResponse(
        id=str(created_listing["_id"]),
        title=created_listing["title"],
        description=created_listing.get("description"),
        category=created_listing["category"],
        condition=created_listing["condition"],
        price=created_listing["price"],
        quantity=created_listing["quantity"],
        images=created_listing.get("images", []),
        tags=created_listing.get("tags", []),
        seller_id=created_listing["seller_id"],
        seller_name=created_listing.get("seller_name"),
        status=created_listing["status"],
        views=created_listing.get("views", 0),
        favorites=created_listing.get("favorites", 0),
        created_at=created_listing["created_at"],
        updated_at=created_listing["updated_at"],
    )

@router.get("/{listing_id}", response_model=ListingResponse)
async def get_listing(request: Request, listing_id: str):
    if not ObjectId.is_valid(listing_id):
        raise HTTPException(status_code=400, detail="Invalid listing ID")
    
    await request.app.mongodb["listings"].update_one(
        {"_id": ObjectId(listing_id)},
        {"$inc": {"views": 1}}
    )
    
    listing = await request.app.mongodb["listings"].find_one({"_id": ObjectId(listing_id)})
    if not listing:
        raise HTTPException(status_code=404, detail="Listing not found")
    
    return ListingResponse(
        id=str(listing["_id"]),
        title=listing["title"],
        description=listing.get("description"),
        category=listing["category"],
        condition=listing["condition"],
        price=listing["price"],
        quantity=listing["quantity"],
        images=listing.get("images", []),
        tags=listing.get("tags", []),
        seller_id=listing["seller_id"],
        seller_name=listing.get("seller_name"),
        status=listing["status"],
        views=listing.get("views", 0),
        favorites=listing.get("favorites", 0),
        created_at=listing["created_at"],
        updated_at=listing["updated_at"],
    )

@router.patch("/{listing_id}", response_model=ListingResponse)
async def update_listing(request: Request, listing_id: str, listing_update: ListingUpdate, user_id: str):
    if not ObjectId.is_valid(listing_id):
        raise HTTPException(status_code=400, detail="Invalid listing ID")
    
    listing = await request.app.mongodb["listings"].find_one({"_id": ObjectId(listing_id)})
    if not listing:
        raise HTTPException(status_code=404, detail="Listing not found")
    
    if listing["seller_id"] != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to update this listing")
    
    update_data = {k: v for k, v in listing_update.model_dump(exclude_unset=True).items() if v is not None}
    if update_data:
        update_data["updated_at"] = datetime.utcnow()
        await request.app.mongodb["listings"].update_one(
            {"_id": ObjectId(listing_id)},
            {"$set": update_data}
        )
    
    updated_listing = await request.app.mongodb["listings"].find_one({"_id": ObjectId(listing_id)})
    
    return ListingResponse(
        id=str(updated_listing["_id"]),
        title=updated_listing["title"],
        description=updated_listing.get("description"),
        category=updated_listing["category"],
        condition=updated_listing["condition"],
        price=updated_listing["price"],
        quantity=updated_listing["quantity"],
        images=updated_listing.get("images", []),
        tags=updated_listing.get("tags", []),
        seller_id=updated_listing["seller_id"],
        seller_name=updated_listing.get("seller_name"),
        status=updated_listing["status"],
        views=updated_listing.get("views", 0),
        favorites=updated_listing.get("favorites", 0),
        created_at=updated_listing["created_at"],
        updated_at=updated_listing["updated_at"],
    )

@router.delete("/{listing_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_listing(request: Request, listing_id: str, user_id: str):
    if not ObjectId.is_valid(listing_id):
        raise HTTPException(status_code=400, detail="Invalid listing ID")
    
    listing = await request.app.mongodb["listings"].find_one({"_id": ObjectId(listing_id)})
    if not listing:
        raise HTTPException(status_code=404, detail="Listing not found")
    
    if listing["seller_id"] != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this listing")
    
    await request.app.mongodb["listings"].delete_one({"_id": ObjectId(listing_id)})

@router.get("/user/{user_id}", response_model=List[ListingResponse])
async def get_user_listings(request: Request, user_id: str):
    if not ObjectId.is_valid(user_id):
        raise HTTPException(status_code=400, detail="Invalid user ID")
    
    listings = []
    cursor = request.app.mongodb["listings"].find({"seller_id": user_id}).sort("created_at", -1)
    
    async for listing in cursor:
        listings.append(
            ListingResponse(
                id=str(listing["_id"]),
                title=listing["title"],
                description=listing.get("description"),
                category=listing["category"],
                condition=listing["condition"],
                price=listing["price"],
                quantity=listing["quantity"],
                images=listing.get("images", []),
                tags=listing.get("tags", []),
                seller_id=listing["seller_id"],
                seller_name=listing.get("seller_name"),
                status=listing["status"],
                views=listing.get("views", 0),
                favorites=listing.get("favorites", 0),
                created_at=listing["created_at"],
                updated_at=listing["updated_at"],
            )
        )
    
    return listings
