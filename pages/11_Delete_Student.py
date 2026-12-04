
import streamlit as st
from database import get_connection

st.title("🗑️ Delete Student")

# Login Check
if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

# HOD and Faculty Access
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
        "Select Student to Delete",
        list(options.keys())
    )

    student = options[selected]

    st.write("**Name:**", student["student_name"])
    st.write("**Roll Number:**", student["roll_no"])
    st.write("**Email:**", student["email"])
    st.write("**Department:**", student["department"])
    st.write("**Semester:**", student["semester"])

    st.warning("Deleting a student is a permanent action.")

    confirm = st.checkbox(
        "I confirm that I want to delete this student."
    )

    if st.button("Delete Student", type="primary"):
        if not confirm:
            st.warning("Please confirm before deleting.")
        else:
            cursor.execute("""
                SELECT COUNT(*) AS total
                FROM Attendance
                WHERE student_id = %s
            """, (student["student_id"],))

            count = cursor.fetchone()["total"]

            if count > 0:
                st.error(
                    "Cannot delete this student because attendance "
                    "records are linked to this student."
                )
            else:
                cursor.execute("""
                    DELETE FROM Students
                    WHERE student_id = %s
                """, (student["student_id"],))

                db.commit()
                st.success("Student Deleted Successfully!")
                st.rerun()

except Exception as error:
    if db:
        db.rollback()
    st.error(f"Error: {error}")

finally:
    if cursor:
        cursor.close()
    if db:
        db.close()
