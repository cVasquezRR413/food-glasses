from fastapi import APIRouter

router = APIRouter(
    prefix="/api",
    tags=["Image Analysis"]
)

@router.get("/ping")
async def ping():
    return {"message": "backend alive"}
