
import streamlit as st
from database import get_connection

st.title("🗑️ Delete Faculty Attendance")

# Login Check
if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

# HOD Only Access
if st.session_state.user["role"] != "HOD":
    st.error("Only HOD can delete faculty attendance!")
    st.stop()

db = None
cursor = None

try:
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            fa.faculty_attendance_id,
            f.name,
            f.email,
            fa.attendance_date,
            fa.entry_time,
            fa.exit_time,
            fa.status
        FROM Faculty_Attendance fa
        JOIN Faculty f
        ON fa.faculty_id = f.faculty_id
        ORDER BY fa.attendance_date DESC
    """)

    records = cursor.fetchall()

    if not records:
        st.info("No faculty attendance records available.")
        st.stop()

    options = {
        f'{r["name"]} - {r["attendance_date"]} - {r["status"]}':
        r["faculty_attendance_id"]
        for r in records
    }

    selected = st.selectbox(
        "Select Attendance Record",
        list(options.keys())
    )

    attendance_id = options[selected]

    st.warning("You are about to delete this attendance record.")

    confirm = st.checkbox(
        "I confirm that I want to delete this attendance."
    )

    if st.button("Delete Attendance", type="primary"):
        if confirm:
            cursor.execute("""
                DELETE FROM Faculty_Attendance
                WHERE faculty_attendance_id = %s
            """, (attendance_id,))

            db.commit()
            st.success("Faculty Attendance Deleted Successfully!")
            st.rerun()
        else:
            st.warning("Please confirm before deleting.")

except Exception as error:
    if db:
        db.rollback()
    st.error(f"Error: {error}")

finally:
    if cursor:
        cursor.close()
    if db:
        db.close()
