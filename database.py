import mysql.connector

def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="AI_Attendance_DB"
        )

        if connection.is_connected():
            print("MySQL Database Connected Successfully!")

        return connection

    except mysql.connector.Error as error:
        print("Database Connection Error:", error)
        return None


if __name__ == "__main__":
    db = get_connection()

    if db:
        db.close()