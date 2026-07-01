from fastapi import APIRouter

api_router = APIRouter()

# Routers will be added here as we build them.
#
# Example:
#
# from app.api.v1.auth import router as auth_router
# api_router.include_router(
#     auth_router,
#     prefix="/auth",
#     tags=["Authentication"]
# )
#
# from app.api.v1.users import router as users_router
# api_router.include_router(
#     users_router,
#     prefix="/users",
#     tags=["Users"]
# )
#
# from app.api.v1.files import router as files_router
# api_router.include_router(
#     files_router,
#     prefix="/files",
#     tags=["Files"]
# )
#
# from app.api.v1.folders import router as folders_router
# api_router.include_router(
#     folders_router,
#     prefix="/folders",
#     tags=["Folders"]
# )