from app.data import users_db as db_module

def get_all_users(role: str = None, is_active: bool = None) -> list[dict]:
    result = db_module.users_db[:]
    if role is not None:
        result = [u for u in result if u["role"] == role]
    if is_active is not None:
        result = [u for u in result if u["is_active"] == is_active]
    return result

def get_user_by_id(user_id: int) -> dict | None:
    for user in db_module.users_db:
        if user["id"] == user_id:
            return user
    return None

def get_user_by_email(email: str) -> dict | None:
    for user in db_module.users_db:
        if user["email"] == email:
            return user
    return None

def create_user(data: dict) -> dict:
    new_user = {"id": db_module.counter[0], **data}
    db_module.users_db.append(new_user)
    db_module.counter[0] += 1
    return new_user

def update_user(user_id: int, data: dict) -> dict:
    for i, user in enumerate(db_module.users_db):
        if user["id"] == user_id:
            db_module.users_db[i] = {"id": user_id, **data}
            return db_module.users_db[i]

def patch_user(user_id: int, data: dict) -> dict:
    for i, user in enumerate(db_module.users_db):
        if user["id"] == user_id:
            db_module.users_db[i].update(data)
            return db_module.users_db[i]

def delete_user(user_id: int) -> None:
    db_module.users_db[:] = [u for u in db_module.users_db if u["id"] != user_id]
