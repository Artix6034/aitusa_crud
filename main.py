from fastapi import FastAPI
from db import Base, engine
from events import router as events_router
from members import router as members_router
import uvicorn
from invites import router as invites_router

app = FastAPI()

Base.metadata.create_all(bind=engine)
app.include_router(invites_router)

app.include_router(events_router)
app.include_router(members_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)