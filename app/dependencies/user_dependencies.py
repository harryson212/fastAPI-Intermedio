from fastapi import HTTPException
from app.services import user_service
from app.schemas.user_schema import ROLES_PERMITIDOS

def get_user_or_404(user_id: int) -> dict:
    """Dependencia: obtiene usuario por ID o lanza 404."""
    user = user_service.get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user

def validate_email_unique(email: str) -> None:
    """Dependencia: valida que el email no exista ya en el sistema."""
    if user_service.get_user_by_email(email):
        raise HTTPException(status_code=400, detail="El email ya está registrado")

def validate_role(role: str) -> None:
    """Dependencia: valida que el rol sea uno de los permitidos."""
    if role not in ROLES_PERMITIDOS:
        raise HTTPException(
            status_code=400,
            detail=f"Rol no permitido. Valores válidos: {ROLES_PERMITIDOS}"
        )

def get_api_config() -> dict:
    """Dependencia: retorna la configuración general de la API."""
    return {
        "app_name": "device_systems",
        "version": "2.0.0",
        "roles_permitidos": ROLES_PERMITIDOS,
    }
