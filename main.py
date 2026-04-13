import uvicorn
from fastapi import FastAPI

from src.routes.api import router

app = FastAPI(title = "Task 3 Image Processor")

app.include_router(router)

if __name__ == "__main__":
    uvicorn.run("main:app", host = "0.0.0.0", port = 8000, reload = True)