from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from contextlib import asynccontextmanager
import os

from api.routers import items, auth, listings, uploads

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.mongodb_client = AsyncIOMotorClient(os.getenv("MONGODB_URL", "mongodb://mongodb:27017"))
    app.mongodb = app.mongodb_client[os.getenv("DB_NAME", "collectorplace")]
    yield
    app.mongodb_client.close()

app = FastAPI(title="CollectorPlace API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://web:3000", "https://localhost"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(listings.router, prefix="/api/listings", tags=["listings"])
app.include_router(items.router, prefix="/api/items", tags=["items"])
app.include_router(uploads.router, prefix="/api/uploads", tags=["uploads"])

@app.get("/")
async def root():
    return {"message": "CollectorPlace API"}

@app.get("/health")
async def health():
    return {"status": "healthy"}
