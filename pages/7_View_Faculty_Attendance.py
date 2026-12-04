
import streamlit as st
import pandas as pd
from database import get_connection

st.title("📋 Faculty Attendance")

# Login Check
if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

# HOD Only Access
if st.session_state.user["role"] != "HOD":
    st.error("Only HOD can view faculty attendance!")
    st.stop()

st.subheader("All Faculty Attendance Records")

db = None
cursor = None

try:
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    query = """
    SELECT
        f.faculty_id,
        f.name AS faculty_name,
        f.email,
        f.department,
        fa.attendance_date,
        fa.entry_time,
        fa.exit_time,
        fa.status
    FROM Faculty_Attendance fa
    JOIN Faculty f
        ON fa.faculty_id = f.faculty_id
    ORDER BY fa.attendance_date DESC
    """

    cursor.execute(query)
    records = cursor.fetchall()

    if records:
        df = pd.DataFrame(records)
        st.dataframe(df, use_container_width=True)

        st.success(f"Total Attendance Records: {len(records)}")

        st.download_button(
            "Download Attendance CSV",
            df.to_csv(index=False).encode("utf-8"),
            "faculty_attendance.csv",
            "text/csv"
        )
    else:
        st.info("No faculty attendance records found yet.")

except Exception as error:
    st.error(f"Error: {error}")

finally:
    if cursor:
        cursor.close()
    if db:
        db.close()
