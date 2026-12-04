
import streamlit as st
from database import get_connection
from datetime import date, time

st.title("➕ Add Faculty Attendance")

# Login Check
if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

if st.session_state.user["role"] != "HOD":
    st.error("Only HOD can add faculty attendance!")
    st.stop()

db = None
cursor = None

try:
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT faculty_id, name, email
        FROM Faculty
        ORDER BY name
    """)

    faculties = cursor.fetchall()

    if not faculties:
        st.info("No faculty registered.")
        st.stop()

    options = {
        f'{f["name"]} ({f["email"]})': f["faculty_id"]
        for f in faculties
    }

    with st.form("faculty_attendance_form"):

        selected = st.selectbox(
            "Select Faculty",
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

        submit = st.form_submit_button("Add Attendance")

    if submit:
        faculty_id = options[selected]

        cursor.execute("""
            SELECT faculty_attendance_id
            FROM Faculty_Attendance
            WHERE faculty_id=%s AND attendance_date=%s
        """, (faculty_id, attendance_date))

        existing = cursor.fetchone()

        if existing:
            st.warning("Attendance already exists for this faculty on this date!")

        else:
            cursor.execute("""
                INSERT INTO Faculty_Attendance
                (faculty_id, attendance_date, entry_time, exit_time, status)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                faculty_id,
                attendance_date,
                entry_time,
                exit_time,
                status
            ))

            db.commit()
            st.success("Faculty Attendance Added Successfully!")

except Exception as error:
    if db:
        db.rollback()
    st.error(f"Error: {error}")

finally:
    if cursor:
        cursor.close()
    if db:
        db.close()
