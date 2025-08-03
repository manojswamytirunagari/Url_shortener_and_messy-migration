from app.models import User
from app.database import SessionLocal

def get_all_users():
    session = SessionLocal()
    users = session.query(User).all()
    session.close()
    return users

def get_user_by_id(user_id):
    session = SessionLocal()
    user = session.query(User).filter(User.id == user_id).first()
    session.close()
    return user

def create_user(name, email):
    session = SessionLocal()
    new_user = User(name=name, email=email)
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    session.close()
    return new_user

def delete_user(user_id):
    session = SessionLocal()
    user = session.query(User).filter(User.id == user_id).first()
    if user:
        session.delete(user)
        session.commit()
    session.close()
    return user
