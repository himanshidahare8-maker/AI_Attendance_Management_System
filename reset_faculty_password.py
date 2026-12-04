
from database import get_connection
from werkzeug.security import generate_password_hash, check_password_hash
from getpass import getpass

email = input("Enter Faculty Email: ").strip()

new_password = getpass("Enter New Password: ")
confirm_password = getpass("Confirm New Password: ")

if new_password != confirm_password:
    print("Passwords do not match!")
    exit()

if len(new_password) < 8:
    print("Password must contain at least 8 characters!")
    exit()

db = get_connection()
cursor = db.cursor()

try:
    cursor.execute(
        "SELECT faculty_id FROM Faculty WHERE email = %s",
        (email,)
    )

    faculty = cursor.fetchone()

    if faculty:
        password_hash = generate_password_hash(new_password)

        cursor.execute("""
            UPDATE Faculty
            SET password_hash = %s
            WHERE email = %s
        """, (password_hash, email))

        db.commit()

        print("Faculty Password Reset Successfully!")
    else:
        print("Faculty account not found!")

except Exception as error:
    db.rollback()
    print("Error:", error)

finally:
    cursor.close()
    db.close()
