from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware

from app.core.database import connect_db, close_db

from app.routes.chat import router as chat_router
from app.routes.booking import router as booking_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_db()
    print("MongoDB Connected Successfully")
    yield
    await close_db()


app = FastAPI(
    title="Electrician Booking Bot",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Chat APIs
app.include_router(
    chat_router,
    prefix="/api",
    tags=["Chat"]
)

# Dashboard APIs
app.include_router(
    booking_router,
    prefix="/api",
    tags=["Bookings"]
)


@app.get("/")
async def root():
    return {
        "message": "Electrician Booking Bot Running"
    }