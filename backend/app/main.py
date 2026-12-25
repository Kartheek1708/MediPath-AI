from fastapi import FastAPI
from app.core.config import settings
from app.api.routes import router
from app.core.errors import global_exception_handler
from fastapi.middleware.cors import CORSMiddleware


# Create FastAPI application
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    description="AI-powered Patient Care Coordination Platform"
)
app.add_exception_handler(Exception, global_exception_handler)

# Register all API routes with version prefix
app.include_router(router, prefix=settings.API_PREFIX)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)    