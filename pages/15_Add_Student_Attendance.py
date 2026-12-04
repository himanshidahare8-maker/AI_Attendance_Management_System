
import streamlit as st
from database import get_connection
from datetime import date, time

st.title("➕ Add Student Attendance")

# Login Check
if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

# HOD and Faculty Access
if st.session_state.user["role"] not in ["HOD", "Faculty"]:
    st.error("Access Denied!")
    st.stop()

st.subheader("Mark Student Attendance")

db = None
cursor = None

try:
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT student_id, roll_no, student_name
        FROM Students
        ORDER BY student_name
    """)

    students = cursor.fetchall()

    if not students:
        st.info("No students registered yet.")
        st.stop()

    options = {
        f'{s["roll_no"]} - {s["student_name"]}': s["student_id"]
        for s in students
    }

    with st.form("add_attendance_form"):

        selected = st.selectbox(
            "Select Student",
            list(options.keys())
        )

        attendance_date = st.date_input(
            "Attendance Date",
            value=date.today()
        )

        status = st.selectbox(
            "Attendance Status",
            ["Present", "Absent", "Late"]
        )

        entry_time = st.time_input(
            "Entry Time",
            value=time(9, 0)
        )

        exit_time = st.time_input(
            "Exit Time",
            value=time(17, 0)
        )

        submit = st.form_submit_button("Mark Attendance")

    if submit:

        student_id = options[selected]

        cursor.execute("""
            SELECT attendance_id
            FROM Attendance
            WHERE student_id=%s AND attendance_date=%s
        """, (student_id, attendance_date))

        existing = cursor.fetchone()

        if existing:
            st.warning(
                "Attendance already exists for this student on this date."
            )

        else:
            if status == "Absent":
                entry = None
                exit_value = None
            else:
                entry = entry_time
                exit_value = exit_time

            cursor.execute("""
                INSERT INTO Attendance
                (student_id, attendance_date, entry_time,
                 exit_time, status)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                student_id,
                attendance_date,
                entry,
                exit_value,
                status
            ))

            db.commit()
            st.success("Student Attendance Added Successfully!")

except Exception as error:
    if db:
        db.rollback()
    st.error(f"Error: {error}")

finally:
    if cursor:
        cursor.close()
    if db:
        db.close()
