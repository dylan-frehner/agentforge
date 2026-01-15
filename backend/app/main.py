"""
AgentForge - Main FastAPI Application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import settings

app = FastAPI(
    title="AgentForge API",
    description="Production-ready agent runtime and orchestration platform",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint"""
    return JSONResponse(
        content={
            "message": "AgentForge API",
            "version": "0.1.0",
            "status": "running",
        }
    )


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return JSONResponse(content={"status": "healthy"})


# TODO: Add API routers
# from app.api.v1 import agents, executions, tools, auth
# app.include_router(agents.router, prefix="/api/v1/agents", tags=["agents"])
# app.include_router(executions.router, prefix="/api/v1/executions", tags=["executions"])
# app.include_router(tools.router, prefix="/api/v1/tools", tags=["tools"])
# app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
