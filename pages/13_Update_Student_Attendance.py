
import streamlit as st
from database import get_connection
from datetime import date, datetime, time, timedelta

st.title("✏️ Update Student Attendance")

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
        SELECT student_id, roll_no, student_name
        FROM Students
        ORDER BY student_name
    """)

    students = cursor.fetchall()

    if not students:
        st.info("No students registered.")

    else:
        options = {
            f'{s["roll_no"]} - {s["student_name"]}': s["student_id"]
            for s in students
        }

        selected = st.selectbox("Select Student", list(options.keys()))
        student_id = options[selected]

        attendance_date = st.date_input(
            "Select Attendance Date",
            value=date.today()
        )

        cursor.execute("""
            SELECT * FROM Attendance
            WHERE student_id=%s AND attendance_date=%s
        """, (student_id, attendance_date))

        record = cursor.fetchone()

        if record:
            st.success("Attendance Record Found!")

            # Convert MySQL timedelta into Python time
            def convert_time(value, default):
                if value is None:
                    return default
                if isinstance(value, timedelta):
                    return (datetime.min + value).time()
                return value

            entry_value = convert_time(
                record["entry_time"], time(9, 0)
            )

            exit_value = convert_time(
                record["exit_time"], time(17, 0)
            )

            with st.form("update_attendance"):

                status_options = ["Present", "Absent", "Late"]

                current_status = record["status"]
                if current_status not in status_options:
                    current_status = "Present"

                status = st.selectbox(
                    "Attendance Status",
                    status_options,
                    index=status_options.index(current_status)
                )

                entry_time = st.time_input(
                    "Entry Time",
                    value=entry_value
                )

                exit_time = st.time_input(
                    "Exit Time",
                    value=exit_value
                )

                submit = st.form_submit_button("Update Attendance")

            if submit:
                cursor.execute("""
                    UPDATE Attendance
                    SET status=%s, entry_time=%s, exit_time=%s
                    WHERE student_id=%s AND attendance_date=%s
                """, (
                    status,
                    entry_time,
                    exit_time,
                    student_id,
                    attendance_date
                ))

                db.commit()
                st.success("Student Attendance Updated Successfully!")
                st.rerun()

        else:
            st.warning(
                "No attendance record found for this student on this date."
            )

except Exception as error:
    if db:
        db.rollback()
    st.error(f"Error: {error}")

finally:
    if cursor:
        cursor.close()
    if db:
        db.close()
