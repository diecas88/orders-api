from app.models.user import User
from app.extensions import db
from flask_jwt_extended import create_access_token
import bcrypt


def register_user(name, lastname, username, email, password, role):
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    user = User(name=name, lastname=lastname, username=username, email=email, password=hashed.decode('utf-8'), role=role)
    db.session.add(user)
    db.session.commit()

    return user

def authenticate_user(email, password):
    user = User.query.filter_by(email=email).first()

    if not user:
        return None

    if not bcrypt.checkpw(password.encode('utf-8'), user.password.encode('utf-8')):
        return None

    token = create_access_token(
        identity=str(user.id),
        additional_claims={
            "role": user.role,
            "username" : user.username
        }
    )

    return token