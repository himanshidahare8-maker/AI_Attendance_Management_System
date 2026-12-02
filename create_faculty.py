
from database import get_connection
from werkzeug.security import generate_password_hash
from getpass import getpass

name = input("Enter Faculty Name: ")
email = input("Enter Faculty Email: ")
password = getpass("Create Faculty Password: ")

password_hash = generate_password_hash(password)

db = get_connection()

if db:
    cursor = db.cursor()

    try:
        query = """
        INSERT INTO Faculty (name, email, password_hash)
        VALUES (%s, %s, %s)
        """

        cursor.execute(query, (name, email, password_hash))
        db.commit()

        print("Faculty Account Created Successfully!")

    except Exception as error:
        print("Error:", error)

    finally:
        cursor.close()
        db.close()
