from fastapi import APIRouter, HTTPException, status
from app.schemas.auth import LoginRequest, AuthResponse
from app.services import ldap_service
from ldap3.core.exceptions import LDAPException

router = APIRouter()

@router.post("/", response_model=AuthResponse)
def login(req: LoginRequest):
    if req.username == "" or req.password == "":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=AuthResponse(
                authenticated=False,
                message="Username and password are required"
            ).model_dump()
        )

    try:
        user_info = ldap_service.authenticate(req.username, req.password)
        return AuthResponse(
            authenticated=True,
            message="Authentication successful",
            user=user_info
        )
    except ValueError as validation_error:
        if "Invalid credentials" in str(validation_error):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=AuthResponse(
                    authenticated=False,
                    message="Invalid username or password"
                ).model_dump()
            )
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=AuthResponse(
                authenticated=False,
                message=str(validation_error)
            ).model_dump()
        )
    except LDAPException:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=AuthResponse(
                authenticated=False,
                message="An error occurred during LDAP authentication"
            ).model_dump()
        )
