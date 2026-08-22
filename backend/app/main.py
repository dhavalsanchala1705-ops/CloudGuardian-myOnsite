from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import health, violations, audit, resources, metrics, scan, remediate, rollback, simulate
from app.database import init_db

app = FastAPI(
    title="CloudGuardian Sentinel API",
    description="Automated Security Scanning, Risk Scoring, and Infrastructure Remediation Engine",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database tables
try:
    init_db()
except Exception as e:
    print(f"Database initialization warning: {e}")

# Unprefixed routes
app.include_router(health.router)
app.include_router(violations.router)
app.include_router(audit.router)
app.include_router(resources.router)
app.include_router(metrics.router)
app.include_router(scan.router)
app.include_router(remediate.router)
app.include_router(rollback.router)
app.include_router(simulate.router)

# Versioned /api/v1 prefix routes
app.include_router(health.router, prefix="/api/v1")
app.include_router(violations.router, prefix="/api/v1")
app.include_router(audit.router, prefix="/api/v1")
app.include_router(resources.router, prefix="/api/v1")
app.include_router(metrics.router, prefix="/api/v1")
app.include_router(scan.router, prefix="/api/v1")
app.include_router(remediate.router, prefix="/api/v1")
app.include_router(rollback.router, prefix="/api/v1")
app.include_router(simulate.router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to CloudGuardian Sentinel API", "status": "online", "docs": "/docs"}