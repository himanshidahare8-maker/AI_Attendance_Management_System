
import streamlit as st
from database import get_connection

st.title("✏️ Update Student Details")

# Login Check
if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

if st.session_state.user["role"] not in ["HOD", "Faculty"]:
    st.error("Access Denied!")
    st.stop()

db = None
cursor = None

try:
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT student_id, roll_no, student_name,
               email, department, semester
        FROM Students
        ORDER BY student_id
    """)

    students = cursor.fetchall()

    if not students:
        st.info("No students registered yet.")
        st.stop()

    options = {
        f'{s["roll_no"]} - {s["student_name"]}': s
        for s in students
    }

    selected = st.selectbox(
        "Select Student",
        list(options.keys())
    )

    student = options[selected]

    with st.form("update_student"):
        name = st.text_input(
            "Student Name",
            value=student["student_name"] or ""
        )

        roll_no = st.text_input(
            "Roll Number",
            value=student["roll_no"] or ""
        )

        email = st.text_input(
            "Email",
            value=student["email"] or ""
        )

        department = st.text_input(
            "Department",
            value=student["department"] or ""
        )

        semester = st.number_input(
            "Semester",
            min_value=1,
            max_value=12,
            value=student["semester"] or 1
        )

        submit = st.form_submit_button("Update Student")

    if submit:
        if name and roll_no and department:
            cursor.execute("""
                UPDATE Students
                SET student_name=%s,
                    roll_no=%s,
                    email=%s,
                    department=%s,
                    semester=%s
                WHERE student_id=%s
            """, (
                name, roll_no, email or None,
                department, semester, student["student_id"]
            ))

            db.commit()
            st.success("Student Details Updated Successfully!")
            st.rerun()
        else:
            st.warning("Please fill required fields.")

except Exception as error:
    if db:
        db.rollback()
    st.error(f"Error: {error}")

finally:
    if cursor:
        cursor.close()
    if db:
        db.close()
