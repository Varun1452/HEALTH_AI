from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Routes
from app.auth.routes import router as auth_router
from app.routes.analyze_xml import router as analyze_xml_router
from app.routes.compare_normal import router as compare_normal_router
from app.routes.history import router as history_router

# Database
from app.db.database import engine
from app.db import models


# ✅ Create FastAPI app FIRST
app = FastAPI(
    title="AI-Based Health Comparison System",
    description="Analyze Apple Health XML data using AI insights",
    version="1.0.0"
)

# ✅ Create DB tables (safe for development)
models.Base.metadata.create_all(bind=engine)

# ✅ CORS (Frontend / Postman / Mobile)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🔐 Authentication APIs
app.include_router(auth_router, prefix="/api")

# 🧠 User vs Self (Baseline)
app.include_router(analyze_xml_router, prefix="/api")

# 🧠 User vs Normal
app.include_router(compare_normal_router, prefix="/api")

# 📜 History API
app.include_router(history_router, prefix="/api")


@app.get("/", tags=["System"])
def root():
    return {
        "message": "Health AI system is running",
        "available_apis": {
            "auth": {
                "signup": "/api/auth/signup",
                "login": "/api/auth/login"
            },
            "user_vs_self": "/api/analyze-xml",
            "user_vs_normal": "/api/compare-normal",
            "history": "/api/history"
        }
    }
