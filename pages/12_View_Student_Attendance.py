
import streamlit as st
import pandas as pd
from database import get_connection

st.title("📋 Student Attendance")

# Login Check
if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

# HOD and Faculty Access
if st.session_state.user["role"] not in ["HOD", "Faculty"]:
    st.error("Access Denied!")
    st.stop()

st.subheader("All Student Attendance Records")

db = None
cursor = None

try:
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    query = """
    SELECT
        s.student_id,
        s.roll_no,
        s.student_name,
        s.department,
        a.attendance_date,
        a.entry_time,
        a.exit_time,
        a.status
    FROM Attendance a
    JOIN Students s
    ON a.student_id = s.student_id
    ORDER BY a.attendance_date DESC
    """

    cursor.execute(query)
    records = cursor.fetchall()

    if records:
        df = pd.DataFrame(records)

        st.dataframe(df, use_container_width=True)

        st.success(
            f"Total Attendance Records: {len(records)}"
        )

        st.download_button(
            "Download Attendance CSV",
            df.to_csv(index=False).encode("utf-8"),
            "student_attendance.csv",
            "text/csv"
        )

    else:
        st.info("No student attendance records found yet.")

except Exception as error:
    st.error(f"Error: {error}")

finally:
    if cursor:
        cursor.close()
    if db:
        db.close()
