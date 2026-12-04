
import streamlit as st
import pandas as pd
from database import get_connection
from datetime import date, timedelta

st.title("👨‍🏫 Faculty Dashboard")

# Login Check
if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

if st.session_state.user["role"] != "Faculty":
    st.error("This dashboard is only for Faculty!")
    st.stop()

faculty_id = st.session_state.user["faculty_id"]

db = None
cursor = None

try:
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    # Faculty Profile
    cursor.execute("""
        SELECT faculty_id, name, email, department
        FROM Faculty
        WHERE faculty_id = %s
    """, (faculty_id,))

    faculty = cursor.fetchone()

    if not faculty:
        st.error("Faculty details not found!")

    else:
        st.subheader("My Profile")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Name:**", faculty["name"])
            st.write("**Faculty ID:**", faculty["faculty_id"])

        with col2:
            st.write("**Email:**", faculty["email"])
            st.write("**Department:**", faculty["department"] or "Not Available")

        st.divider()

        # Today's Attendance
        st.subheader("Today's Attendance")

        cursor.execute("""
            SELECT status, entry_time, exit_time
            FROM Faculty_Attendance
            WHERE faculty_id = %s
            AND attendance_date = %s
        """, (faculty_id, date.today()))

        today_record = cursor.fetchone()

        if today_record:
            col1, col2, col3 = st.columns(3)

            col1.metric("Status", today_record["status"])
            col2.metric("Entry Time", str(today_record["entry_time"] or "-"))
            col3.metric("Exit Time", str(today_record["exit_time"] or "-"))
        else:
            st.info("Today's attendance has not been added yet.")

        st.divider()

        # Last 30 Days Attendance
        st.subheader("Last 30 Days Attendance")

        start_date = date.today() - timedelta(days=30)

        cursor.execute("""
            SELECT attendance_date, entry_time, exit_time, status
            FROM Faculty_Attendance
            WHERE faculty_id = %s
            AND attendance_date BETWEEN %s AND %s
            ORDER BY attendance_date DESC
        """, (faculty_id, start_date, date.today()))

        records = cursor.fetchall()

        if records:
            df = pd.DataFrame(records)

            present = sum(r["status"] == "Present" for r in records)
            absent = sum(r["status"] == "Absent" for r in records)
            late = sum(r["status"] == "Late" for r in records)

            col1, col2, col3 = st.columns(3)

            col1.metric("Present", present)
            col2.metric("Absent", absent)
            col3.metric("Late", late)

            st.dataframe(df, use_container_width=True)

            st.download_button(
                "Download My Attendance",
                df.to_csv(index=False).encode("utf-8"),
                "my_faculty_attendance.csv",
                "text/csv"
            )

        else:
            st.info("No attendance records found in the last 30 days.")

except Exception as error:
    st.error(f"Error: {error}")

finally:
    if cursor:
        cursor.close()
    if db:
        db.close()
