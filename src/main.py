import logging
from fastapi import FastAPI
from routes import router
from Agents import Workflow
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app:FastAPI):
    app.state.workflow = Workflow()
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(router)
