
import fastapi
import uvicorn
from fastapi.responses import JSONResponse
from pydantic import BaseModel

# Initialize FastAPI
app = fastapi.FastAPI()


# Login request validation
class UserRequest(BaseModel):
    id: int
    username: str


# Define routes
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
        "msg": "The server is working"
    }


@app.post("/users")
async def users_page(data: UserRequest):

    username = data.username
    id = data.id

    if not username or not id:
        return JSONResponse(
            status_code=400,
            content={
                "status": 400,
                "msg": "Please fill in all information"
            }
        )

    return {
        "status": 200,
        "msg": "Login success",
        "user": {
            "username": username
        }
    }


# Main
if __name__ == "__main__":
    uvicorn.run(
        app="main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
