
from database import get_connection
from werkzeug.security import check_password_hash
from getpass import getpass

db = get_connection()
cursor = db.cursor(dictionary=True)

role = input("Enter role (HOD/Faculty): ").strip()

if role == "HOD":
    table = "HOD"
    password_field = "password"
elif role == "Faculty":
    table = "Faculty"
    password_field = "password_hash"
else:
    print("Invalid role!")
    cursor.close()
    db.close()
    exit()

email = input("Enter email: ").strip()
password = getpass("Enter password: ")

cursor.execute(
    f"SELECT * FROM {table} WHERE email = %s",
    (email,)
)

user = cursor.fetchone()

if user:
    result = check_password_hash(user[password_field], password)

    if result:
        print("Password Verification: SUCCESS")
    else:
        print("Password Verification: FAILED")
else:
    print("Account not found!")

cursor.close()
db.close()
