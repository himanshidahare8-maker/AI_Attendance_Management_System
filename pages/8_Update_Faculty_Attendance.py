
import streamlit as st
from database import get_connection
from datetime import date, time

st.title("✏️ Update Faculty Attendance")

# Login Check
if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

# HOD Only Access
if st.session_state.user["role"] != "HOD":
    st.error("Only HOD can update faculty attendance!")
    st.stop()

db = None
cursor = None

try:
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT faculty_id, name
        FROM Faculty
        ORDER BY name
    """)

    faculty_list = cursor.fetchall()

    if not faculty_list:
        st.info("No faculty registered.")
        st.stop()

    faculty_options = {
        f'{f["faculty_id"]} - {f["name"]}': f["faculty_id"]
        for f in faculty_list
    }

    selected_faculty = st.selectbox(
        "Select Faculty",
        list(faculty_options.keys())
    )

    faculty_id = faculty_options[selected_faculty]

    attendance_date = st.date_input(
        "Select Attendance Date",
        value=date.today()
    )

    cursor.execute("""
        SELECT * FROM Faculty_Attendance
        WHERE faculty_id=%s AND attendance_date=%s
    """, (faculty_id, attendance_date))

    record = cursor.fetchone()

    if record:
        st.success("Attendance Record Found!")

        with st.form("update_attendance"):
            status = st.selectbox(
                "Attendance Status",
                ["Present", "Absent", "Late"],
                index=["Present", "Absent", "Late"].index(
                    record["status"]
                    if record["status"] in ["Present", "Absent", "Late"]
                    else "Present"
                )
            )

            entry_time = st.time_input(
                "Entry Time",
                value=record["entry_time"] or time(9, 0)
            )

            exit_time = st.time_input(
                "Exit Time",
                value=record["exit_time"] or time(17, 0)
            )

            submit = st.form_submit_button("Update Attendance")

        if submit:
            cursor.execute("""
                UPDATE Faculty_Attendance
                SET status=%s, entry_time=%s, exit_time=%s
                WHERE faculty_id=%s AND attendance_date=%s
            """, (
                status,
                entry_time,
                exit_time,
                faculty_id,
                attendance_date
            ))

            db.commit()
            st.success("Faculty Attendance Updated Successfully!")
            st.rerun()

    else:
        st.warning("No attendance record found for this faculty on this date.")

except Exception as error:
    if db:
        db.rollback()
    st.error(f"Error: {error}")

finally:
    if cursor:
        cursor.close()
    if db:
        db.close()
