
import os
import dotenv

import fastapi
import uvicorn

from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

dotenv.load_dotenv()

# Initialize FastAPI
app = fastapi.FastAPI()

# Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        os.getenv("FRONTEND_URL", "http://localhost:5173")
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database (temporary memory storage)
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
    return {
        "status": 200,
        "msg": "Fetch success",
        "info": ALL_USERS
    }


@app.post("/users")
async def users_page(data: UserRequest):

    if not data.username.strip():
        return JSONResponse(
            status_code=400,
            content={
                "status": 400,
                "msg": "Please fill in all information"
            }
        )

    ALL_USERS.append({
        "id": data.id,
        "username": data.username
    })
    print(ALL_USERS)
    return {
        "status": 201,
        "msg": "Added successfully",
        "info": ALL_USERS
    }


# Main
if __name__ == "__main__":
    uvicorn.run(
        app="main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 3000)),
        reload=True
    )
