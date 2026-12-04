
import streamlit as st
from database import get_connection

st.title("🗑️ Delete Student Attendance")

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
        SELECT
            a.attendance_id,
            s.student_name,
            s.roll_no,
            a.attendance_date,
            a.entry_time,
            a.exit_time,
            a.status
        FROM Attendance a
        JOIN Students s
        ON a.student_id = s.student_id
        ORDER BY a.attendance_date DESC
    """)

    records = cursor.fetchall()

    if not records:
        st.info("No student attendance records available.")
        st.stop()

    options = {
        f'{r["roll_no"]} - {r["student_name"]} - '
        f'{r["attendance_date"]} - {r["status"]}':
        r["attendance_id"]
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

        if not confirm:
            st.warning("Please confirm before deleting.")

        else:
            cursor.execute("""
                SELECT COUNT(*) AS total
                FROM Attendance_Changes
                WHERE attendance_id = %s
            """, (attendance_id,))

            changes = cursor.fetchone()["total"]

            if changes > 0:
                st.error(
                    "This attendance has change history. "
                    "It cannot be deleted because the audit record "
                    "must be preserved."
                )
            else:
                cursor.execute("""
                    DELETE FROM Attendance
                    WHERE attendance_id = %s
                """, (attendance_id,))

                db.commit()
                st.success("Student Attendance Deleted Successfully!")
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
