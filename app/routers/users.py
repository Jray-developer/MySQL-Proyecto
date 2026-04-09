from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.db_mysql import get_db
from app.models.user import User

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/")
def read_users(db: Session = Depends(get_db)):
    return db.query(User).all()


@router.post("/")
def create_user(name: str, email: str, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="El correo ya está registrado")

    new_user = User(name=name, email=email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.put("/{user_id}")
def update_user(user_id: int, name: str, email: str, db: Session = Depends(get_db)):
    user_db = db.query(User).filter(User.id == user_id).first()
    if not user_db:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    user_db.name = name
    user_db.email = email

    db.commit()
    db.refresh(user_db)
    return user_db


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(User).filter(User.id == user_id).first()
    if not user_db:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    db.delete(user_db)
    db.commit()
    return {"message": f"Usuario con ID {user_id} eliminado correctamente"}
