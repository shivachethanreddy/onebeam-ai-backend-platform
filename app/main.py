from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi

from app.auth.api import router as auth_router
from app.entities.api import router as entity_router
from app.workflows.api import router as workflow_router
from app.realtime.ws import router as ws_router


app = FastAPI(title="Onebeam Mini Backend")


# 🔐 Proper Swagger BearerAuth integration (FINAL VERSION)
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title="Onebeam API",
        version="1.0.0",
        description="AI Workflow Builder API",
        routes=app.routes,
    )

    # Define Bearer auth scheme
    openapi_schema["components"]["securitySchemes"] = {
        "HTTPBearer": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
        }
    }

    # Attach BearerAuth to EVERY endpoint automatically
    for path in openapi_schema["paths"].values():
        for method in path.values():
            method["security"] = [{"HTTPBearer": []}]

    app.openapi_schema = openapi_schema
    return app.openapi_schema


# Override default OpenAPI generator
app.openapi = custom_openapi


# Register routers
app.include_router(auth_router, prefix="/auth")
app.include_router(entity_router, prefix="/entities")
app.include_router(workflow_router, prefix="/workflows")
app.include_router(ws_router)


@app.get("/")
def root():
    return {"message": "Onebeam backend running"}
