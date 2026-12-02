
from werkzeug.security import generate_password_hash, check_password_hash


def hash_password(password):
    return generate_password_hash(password)


def verify_password(password, password_hash):
    return check_password_hash(password_hash, password)


from database import get_connection

def login_user(email, password, role):

    db = get_connection()

    if db is None:
        return None

    cursor = db.cursor(dictionary=True)

    try:
        if role == "HOD":
            query = "SELECT * FROM HOD WHERE email = %s"
        else:
            query = "SELECT * FROM Faculty WHERE email = %s"

        cursor.execute(query, (email,))
        user = cursor.fetchone()

        if user and verify_password(password, user["password"] if role == "HOD" else user["password_hash"]):
            return user

        return None

    finally:
        cursor.close()
        db.close()
