from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.api.routes import router as ldap_router
from app.schemas.auth import AuthResponse

app = FastAPI(title="LDAP Service")

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content=AuthResponse(
            authenticated=False,
            message="Invalid request payload (malformed JSON)"
        ).model_dump(),
    )

app.include_router(ldap_router, prefix="/ldap/login", tags=["auth"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9012)
