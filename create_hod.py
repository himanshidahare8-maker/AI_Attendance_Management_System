
from database import get_connection
from werkzeug.security import generate_password_hash
from getpass import getpass

name = input("Enter HOD Name: ")
email = input("Enter HOD Email: ")
password = getpass("Create HOD Password: ")

password_hash = generate_password_hash(password)

db = get_connection()

if db:
    cursor = db.cursor()

    try:
        query = """
        INSERT INTO HOD (name, email, password)
        VALUES (%s, %s, %s)
        """

        cursor.execute(query, (name, email, password_hash))
        db.commit()

        print("HOD Account Created Successfully!")

    except Exception as error:
        print("Error:", error)

    finally:
        cursor.close()
        db.close()
