
import streamlit as st
import pandas as pd
from database import get_connection
from datetime import date, timedelta

st.title("📅 Faculty Attendance History")

# Login Check
if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

if st.session_state.user["role"] != "HOD":
    st.error("Only HOD can view faculty attendance history!")
    st.stop()

db = None
cursor = None

try:
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT faculty_id, name, email, department
        FROM Faculty
        ORDER BY name
    """)

    faculties = cursor.fetchall()

    if not faculties:
        st.info("No faculty registered.")

    else:
        options = {
            f'{f["name"]} ({f["email"]})': f["faculty_id"]
            for f in faculties
        }

        selected = st.selectbox(
            "Select Faculty",
            list(options.keys())
        )

        faculty_id = options[selected]

        st.subheader("Select Date Range")

        col1, col2 = st.columns(2)

        with col1:
            start_date = st.date_input(
                "From Date",
                value=date.today() - timedelta(days=60)
            )

        with col2:
            end_date = st.date_input(
                "To Date",
                value=date.today()
            )

        if start_date > end_date:
            st.error("From Date cannot be after To Date!")

        else:
            cursor.execute("""
                SELECT attendance_date, entry_time, exit_time, status
                FROM Faculty_Attendance
                WHERE faculty_id=%s
                AND attendance_date BETWEEN %s AND %s
                ORDER BY attendance_date DESC
            """, (faculty_id, start_date, end_date))

            records = cursor.fetchall()

            if records:
                df = pd.DataFrame(records)

                st.dataframe(df, use_container_width=True)

                total = len(records)
                present = sum(r["status"] == "Present" for r in records)
                absent = sum(r["status"] == "Absent" for r in records)
                late = sum(r["status"] == "Late" for r in records)

                col1, col2, col3, col4 = st.columns(4)

                col1.metric("Total Records", total)
                col2.metric("Present", present)
                col3.metric("Absent", absent)
                col4.metric("Late", late)

                st.download_button(
                    "Download Faculty Attendance",
                    df.to_csv(index=False).encode("utf-8"),
                    "faculty_attendance_history.csv",
                    "text/csv"
                )

            else:
                st.info("No attendance records found for this date range.")

except Exception as error:
    st.error(f"Error: {error}")

finally:
    if cursor:
        cursor.close()
    if db:
        db.close()
