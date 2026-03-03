import logging
from fastapi import FastAPI
from src.routes import router
from src.Agents import Workflow
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app:FastAPI):
    app.state.workflow = Workflow()
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(router)
