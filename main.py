from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text 
from app.db.deps import get_db
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    debug=settings.DEBUG
)

@app.get("/")
def read_root() -> object:
    return {"message": "Welcome to EBook Generator API"}

@app.get("/health")
def health_check() -> object:
    return {"status": "ok", "version": settings.VERSION} 

@app.get("/db-check")
def db_check(db: Session = Depends(get_db)) -> object:
    try: 
        db.execute(text("SELECT 1"))
        return {"db_status": "connected"}
    except Exception as e: 
        return {"db_status": "error", "detail": str(e)}