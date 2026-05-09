from fastapi import FastAPI
from app.startup import lifespan

app = FastAPI(
    lifespan=lifespan
)