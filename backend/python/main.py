
import os
import dotenv
import json

import fastapi
import uvicorn

from contextlib import asynccontextmanager
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from redis.exceptions import RedisError
from pydantic import BaseModel

from config.redis import configRedis, RedisConnection

dotenv.load_dotenv()


@asynccontextmanager
async def lifespan(app: fastapi.FastAPI):
    # Startup
    connection = await RedisConnection()
    if not connection:
        print("Redis unavailable. Running without cache.")

    yield

    # Shutdown
    await configRedis.aclose()


# Initialize FastAPI
app = fastapi.FastAPI(lifespan=lifespan)

# Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        os.getenv("FRONTEND_URL")
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Database 
ALL_USERS = []


# Request validation
class UserRequest(BaseModel):
    id: str
    username: str


# Routes
@app.get("/")
async def landing_page():
    return {
        "status": 200,
        "msg": "Welcome to landing page"
    }


@app.get("/health")
async def health_page():
    return {
        "status": 200,
        "msg": "The server is working..."
    }


@app.get("/users")
async def all_users_page():
    try:
        cached_users = await configRedis.lrange("users", 0, -1)
        all_users = [ json.loads(user) for user in cached_users ]
        if cached_users:
            return {
                "status": 200,
                "msg": "Fetch success (Cache)",
                "info": all_users
            }

    except RedisError as error:
        print("Redis cache unavailable:", error)

    # Fetch from main database
    all_users = ALL_USERS

    # Try updating cache
    try:
        if all_users:
            await configRedis.delete("users")
            await configRedis.lpush(
                "users",
                [json.dumps(user) for user in all_users],
            )
            await configRedis.expire("users", 300)
    except RedisError:
        print("Unable to update Redis cache")

    return {
        "status": 200,
        "msg": "Fetch success (Database)",
        "info": all_users
    }

@app.post("/users")
async def users_page(data: UserRequest):

    if not data.id.strip() or not data.username.strip():
        return JSONResponse(
            status_code=400,
            content={
                "status": 400,
                "msg": "Please fill in all information"
            }
        )

    new_user = {
        "id": data.id.strip(),
        "username": data.username.strip()
    }

    # 1. Save to main database
    ALL_USERS.append(new_user)

    # 2. Update Redis cache
    try:
        await configRedis.rpush("users", json.dumps(new_user))
        await configRedis.expire("users", 300)

        message = "Added successfully (Database + Cache)"

    except RedisError:
        message = "Added successfully (Database only)"

    return {
        "status": 201,
        "msg": message,
        "info": ALL_USERS
    }


# Main
if __name__ == "__main__":
    uvicorn.run(
        app="main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT")),
        reload=True
    )
