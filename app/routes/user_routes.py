from fastapi import APIRouter, Depends, status
from app.schemas.user_schema import UserCreate, UserUpdate, UserPatch, UserResponse
from app.services import user_service
from app.dependencies.user_dependencies import (
    get_user_or_404,
    validate_email_unique,
    validate_role,
)

router = APIRouter(prefix="/users", tags=["Users"])


@router.get(
    "/",
    response_model=list[UserResponse],
    summary="Listar usuarios",
    description="Retorna todos los usuarios. Se puede filtrar por rol o estado activo.",
    response_description="Lista de usuarios",
)
def list_users(role: str = None, is_active: bool = None):
    return user_service.get_all_users(role=role, is_active=is_active)


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Obtener usuario por ID",
    description="Retorna un usuario específico usando su ID como path parameter.",
    response_description="Datos del usuario",
)
def get_one_user(user: dict = Depends(get_user_or_404)):
    return user


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear usuario",
    description="Registra un nuevo usuario. El email debe ser único y el rol debe ser admin, support o user.",
    response_description="Usuario creado",
)
def create(data: UserCreate):
    validate_role(data.role)
    validate_email_unique(data.email)
    return user_service.create_user(data.model_dump())


@router.put(
    "/{user_id}",
    response_model=UserResponse,
    summary="Actualizar usuario completo",
    description="Reemplaza completamente la información de un usuario existente (PUT).",
    response_description="Usuario actualizado",
)
def update(data: UserUpdate, user: dict = Depends(get_user_or_404)):
    validate_role(data.role)
    # Si cambia de email, validar que el nuevo no esté en uso por otro
    if data.email != user["email"]:
        validate_email_unique(data.email)
    return user_service.update_user(user["id"], data.model_dump())


@router.patch(
    "/{user_id}",
    response_model=UserResponse,
    summary="Actualizar usuario parcialmente",
    description="Modifica solo los campos enviados. Si no se envía ningún campo retorna 400.",
    response_description="Usuario actualizado parcialmente",
)
def patch(data: UserPatch, user: dict = Depends(get_user_or_404)):
    campos = data.model_dump(exclude_unset=True)
    if not campos:
        from fastapi import HTTPException
        raise HTTPException(status_code=400, detail="No se enviaron datos para actualizar")
    if "role" in campos:
        validate_role(campos["role"])
    if "email" in campos and campos["email"] != user["email"]:
        validate_email_unique(campos["email"])
    return user_service.patch_user(user["id"], campos)


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar usuario",
    description="Elimina un usuario existente por su ID. Retorna 204 si fue exitoso.",
)
def delete(user: dict = Depends(get_user_or_404)):
    user_service.delete_user(user["id"])
