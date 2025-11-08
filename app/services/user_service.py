from app.models.user import User, UserRole
from app.extensions import db, bcrypt

# I used this website for password hash => https://www.geeksforgeeks.org/python/password-hashing-with-bcrypt-in-flask/

def signup(username, password, role_str):
    role = UserRole(role_str)
    hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

    user = User(username=username, password=hashed_password, role=role)
    db.session.add(user)
    db.session.commit()

    return user

def verify_password(user, password):
    return bcrypt.check_password_hash(user.password, password)
