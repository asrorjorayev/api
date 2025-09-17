from fastapi import APIRouter

comment_router = APIRouter()

@comment_router.get("/")
def handle_comments():
    return {"message": "Barcha kommentlar"}
