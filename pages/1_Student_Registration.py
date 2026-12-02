
import streamlit as st
import mysql.connector
import os

# Check login and user role

if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

if st.session_state.user["role"] not in ["HOD", "Faculty"]:
    st.error("You are not authorized!")
    st.stop()

st.title("🎓 Student Registration")

st.subheader("Register New Student")

with st.form("student_form"):

    name = st.text_input("Student Name")
    roll_no = st.text_input("Roll Number")
    email = st.text_input("Email")
    department = st.text_input("Department")
    semester = st.number_input("Semester", min_value=1, max_value=12, step=1)
    photo = st.file_uploader("Upload Student Photo", type=["jpg", "jpeg", "png"])

    submit = st.form_submit_button("Register Student")

    if submit:

        if name and roll_no and photo:

            folder = "images/students"
            os.makedirs(folder, exist_ok=True)

            file_path = os.path.join(folder, roll_no + ".jpg")

            with open(file_path, "wb") as file:
                file.write(photo.getbuffer())

            db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="root",
                database="AI_Attendance_DB"
            )

            cursor = db.cursor()

            query = """
            INSERT INTO Students
            (roll_no, student_name, email, department, semester, image_path)
            VALUES (%s, %s, %s, %s, %s, %s)
            """

            cursor.execute(query, (
                roll_no, name, email, department,
                semester, file_path
            ))

            db.commit()
            cursor.close()
            db.close()

            st.success("Student Registered Successfully!")

        else:
            st.warning("Name, Roll Number and Photo are required.")
