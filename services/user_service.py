from sqlalchemy.orm import Session
from models.user import User

# CREATE
def create_user(db: Session, user):
    db_user = User(name=user.name, email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# GET ALL
def get_users(db: Session):
    return db.query(User).all()

# GET ONE
def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

# UPDATE
def update_user(db: Session, user_id: int, user_data):
    user = get_user(db, user_id)
    if user:
        user.name = user_data.name
        user.email = user_data.email
        db.commit()
        db.refresh(user)
    return user

# DELETE
def delete_user(db: Session, user_id: int):
    user = get_user(db, user_id)
    if user:
        db.delete(user)
        db.commit()
    return user
