
from functions.get_opened_apps import ApplicationUse
from fastapi import APIRouter, Response


router = APIRouter()



@router.get("/screen")
async def get_screenshot():
    photo_bytes = ApplicationUse().make_screenshot()
    return Response(
        content=photo_bytes, 
    )