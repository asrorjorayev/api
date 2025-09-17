from fastapi import APIRouter

blog_router = APIRouter()

@blog_router.get("/")
def handle_blogs():
    return {"message": "Barcha bloglar"}
