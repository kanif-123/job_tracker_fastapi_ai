from fastapi import FastAPI, Depends
from app.core.config import settings
from typing import Annotated
from sqlalchemy import text
from app.db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession

app = FastAPI(title = settings.app_name)
# reusealble Database Dependency 
# dbsession = Annotated[AsyncSession, Depends(get_db)]


@app.get("/")
async def home():
    return{
        "message": "Welcome to the job tracker"
    }

@app.get("/health")
async def health(db : Annotated[AsyncSession, Depends(get_db)]):
     await db.execute(text("SELECT 1"))
# create a session or session is started manually
      
  
     return{
        "status": "ok",  "database": "ok"
    }