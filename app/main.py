from fastapi import FastAPI
from .database import engine, Base
from .routes import auth_routes, user_routes, service_routes, booking_routes, review_routes
from fastapi.middleware.cors import CORSMiddleware

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="KaziLink Backend API",
    description="REST API for KaziLink application",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_routes.router, prefix="/api/v1")
app.include_router(user_routes.router, prefix="/api/v1")
app.include_router(service_routes.router, prefix="/api/v1")
app.include_router(booking_routes.router, prefix="/api/v1")
app.include_router(review_routes.router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to KaziLink API. Visit /docs for documentation."}
