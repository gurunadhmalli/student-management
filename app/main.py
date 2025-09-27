from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# from fastapi.staticfiles import StaticFiles
# from fastapi.templating import Jinja2Templates

# Routers
from app.routes.teachers import router as teachers_router
from app.routes.classes import router as classes_router
from app.routes.subjects import router as subjects_router
from app.routes.attendance import router as attendance_router
from app.routes.marks_assignments import router as marks_assignments_router
from app.routes.students import router as students_router
from app.routes.auth import router as auth_router  # import the router object

# Database + Models
from app import models
from app.database import engine

# ------------------- App Init -------------------
app = FastAPI(title="Student Management System")

# ✅ CORS (allow frontend connections)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Mount static files (CSS/JS/images)
# app.mount("/static", StaticFiles(directory="frontend"), name="static")

# ✅ Templates (HTML)
# templates = Jinja2Templates(directory="frontend")

# ✅ Auto-create all database tables
models.Base.metadata.create_all(bind=engine)

# ------------------- Routers -------------------
app.include_router(auth_router)
app.include_router(students_router)
app.include_router(teachers_router)
app.include_router(classes_router)
app.include_router(subjects_router)
app.include_router(attendance_router)
app.include_router(marks_assignments_router)

# ------------------- Health Check -------------------
# @app.get("/", tags=["Health"])
# def root():
#     return {"message": "✅ Student Management System API is running"}

# # ------------------- Example Frontend Route -------------------
# from fastapi import Request

# @app.get("/dashboard", tags=["Frontend"])
# def dashboard(request: Request):
#     """
#     Render dashboard HTML page.
#     """
#     return templates.TemplateResponse("dashboard.html", {"request": request})
