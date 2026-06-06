# device_systems — EV08

**FastAPI Intermedio:** CRUD completo, Manejo de Errores, Swagger/OpenAPI y Dependency Injection.

## Descripción

API REST para la gestión de usuarios del sistema `device_systems`. Esta versión evoluciona el EV07 incorporando:

- CRUD completo (GET, POST, PUT, PATCH, DELETE)
- Manejo de errores con `HTTPException`
- Códigos de estado HTTP correctos
- Documentación automática con Swagger/OpenAPI
- Reutilización de lógica mediante `Depends()`
- Datos en memoria (sin base de datos)

## Tecnologías

- Python 3.10+
- FastAPI
- Uvicorn
- Pydantic v2

## Instalación de dependencias

```bash
pip install -r requirements.txt
```

## Ejecución del servidor

```bash
uvicorn app.main:app --reload
```

## Endpoints

| Método | Ruta | Descripción | Código |
|--------|------|-------------|--------|
| GET | /users | Listar usuarios (filtrar por rol o estado) | 200 |
| GET | /users/{id} | Obtener usuario por ID | 200 |
| POST | /users | Crear usuario | 201 |
| PUT | /users/{id} | Actualizar usuario completo | 200 |
| PATCH | /users/{id} | Actualizar usuario parcialmente | 200 |
| DELETE | /users/{id} | Eliminar usuario | 204 |

## Códigos de estado HTTP

| Caso | Código |
|------|--------|
| Listar / Consultar | 200 OK |
| Crear | 201 Created |
| Actualizar | 200 OK |
| Eliminar | 204 No Content |
| Usuario no encontrado | 404 Not Found |
| Email duplicado / Rol no válido | 400 Bad Request |
| Datos inválidos (Pydantic) | 422 Unprocessable Entity |
| PATCH sin datos | 400 Bad Request |

## Dependency Injection con Depends()

Las dependencias reutilizables están en `app/dependencies/user_dependencies.py`:

- `get_user_or_404(user_id)` — busca el usuario o lanza 404
- `validate_email_unique(email)` — valida que el email no esté duplicado
- `validate_role(role)` — valida que el rol sea permitido
- `get_api_config()` — retorna configuración general de la API

Se usan en las rutas con `Depends()`:
```python
def get_one_user(user: dict = Depends(get_user_or_404)):
    return user
```

## Estructura del proyecto

```
device_systems/
├── app/
│   ├── main.py
│   ├── data/
│   │   └── users_db.py          # Base de datos en memoria
│   ├── schemas/
│   │   └── user_schema.py       # Modelos Pydantic
│   ├── services/
│   │   └── user_service.py      # Lógica de negocio
│   ├── dependencies/
│   │   └── user_dependencies.py # Depends() reutilizables
│   └── routes/
│       └── user_routes.py       # Definición de endpoints
├── requirements.txt
└── README.md
```

## Documentación automática

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Agregar Usuario

![Agregar Usuario](images/agregar.png)

## Actualizar Usuario

![Actualizar Usuario](images/actualizar.png)

## Eliminar Usuario

![Eliminar Usuario](images/eliminar.png)