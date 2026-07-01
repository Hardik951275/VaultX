from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def folders_home():
    return {
        "module": "Folders",
        "status": "Ready"
    }
    