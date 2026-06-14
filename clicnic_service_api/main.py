from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from database import engine, Base
from routers import users, auth_router, clinics

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup
    async with engine.begin() as conn:
        # Avoid dropping tables in production. Using for dev purposes.
        # await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(
    title="Clinic Service API",
    description="API for searching and managing local clinic services, supporting SDG 3: Good Health and Well-being.",
    version="1.0.0",
    lifespan=lifespan
)

# CORS configuration
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router.router)
app.include_router(users.router)
app.include_router(clinics.router)

@app.get("/")
async def root():
    return {"message": "Welcome to the Clinic Service API. Visit /docs for Swagger documentation."}
