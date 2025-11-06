from fastapi import FastAPI
from .api.routers import router as document_router

app = FastAPI(title="S3P Simple API")

app.include_router(document_router)
