from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import uvicorn
import os

from .database import engine, get_db
from . import models
from . import schemas
from . import crud
from .routers import users, courses, votes, comments, requests, admin
from .auth import create_access_token, get_current_user
from datetime import timedelta

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="GenAI Training Hub API",
    description="Platform for managing and discovering GenAI training resources",
    version="1.0.0"
)

origins = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://localhost:8000").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(courses.router, prefix="/api/courses", tags=["courses"])
app.include_router(votes.router, prefix="/api/votes", tags=["votes"])
app.include_router(comments.router, prefix="/api/comments", tags=["comments"])
app.include_router(requests.router, prefix="/api/requests", tags=["training-requests"])
app.include_router(admin.router, prefix="/api/admin", tags=["admin"])

# Auth endpoints - must be before static file mounting
@app.post("/api/auth/login", response_model=schemas.Token)
async def login(login_request: schemas.LoginRequest, db: Session = Depends(get_db)):
    user = crud.get_user_by_email(db, email=login_request.email)
    
    if not user:
        user = crud.create_user(
            db, 
            schemas.UserCreate(
                email=login_request.email,
                full_name=login_request.email.split("@")[0],
                is_admin=login_request.email == os.getenv("ADMIN_EMAIL", "admin@gbt.com")
            )
        )
    
    crud.update_user_login(db, user.id)
    
    access_token_expires = timedelta(minutes=1440)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/api/auth/me", response_model=schemas.User)
async def get_current_user_info(current_user: models.User = Depends(get_current_user)):
    return current_user

@app.post("/api/auth/logout")
async def logout():
    return {"message": "Logged out successfully"}

# Mount static files if they exist
static_dir = "/app/static"
if os.path.exists(static_dir):
    # Mount the built React app's static directory
    app.mount("/static", StaticFiles(directory=f"{static_dir}/static"), name="static")
    
    @app.get("/")
    async def read_index():
        return FileResponse(f"{static_dir}/index.html")
    
    # Serve favicon if it exists
    if os.path.exists(f"{static_dir}/favicon.ico"):
        @app.get("/favicon.ico")
        async def favicon():
            return FileResponse(f"{static_dir}/favicon.ico")
    
    # Catch-all route for React Router (must be last)
    @app.get("/{full_path:path}")
    async def serve_spa(full_path: str):
        # Don't serve SPA for API routes, docs, or static files
        if (full_path.startswith("api/") or 
            full_path.startswith("docs") or 
            full_path.startswith("redoc") or
            full_path.startswith("openapi.json") or
            full_path.startswith("static/")):
            raise HTTPException(status_code=404, detail="Not found")
        return FileResponse(f"{static_dir}/index.html")
else:
    @app.get("/")
    async def root():
        return {"message": "GenAI Training Hub API", "version": "1.0.0"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)