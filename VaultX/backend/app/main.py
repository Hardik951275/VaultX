from fastapi import FastAPI
from app.config.settings import settings
from app.api.v1.router import api_router


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION
)


@app.get("/")
def home():

    return {

        "application": settings.APP_NAME,

        "version": settings.VERSION,

        "debug": settings.DEBUG

    }

app.include_router(
    api_router,
    prefix=settings.API_PREFIX,
)


app.include_router(
    api_router,
    prefix="/api/v1",
)