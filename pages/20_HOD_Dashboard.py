
import streamlit as st
import pandas as pd
from database import get_connection
from datetime import date

st.title("👨‍💼 HOD Dashboard")

# Login Check
if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

if st.session_state.user["role"] != "HOD":
    st.error("Only HOD can access this Dashboard!")
    st.stop()

db = None
cursor = None

try:
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    # Total Faculty
    cursor.execute("SELECT COUNT(*) AS total FROM Faculty")
    total_faculty = cursor.fetchone()["total"]

    # Total Students
    cursor.execute("SELECT COUNT(*) AS total FROM Students")
    total_students = cursor.fetchone()["total"]

    st.subheader("Overall Statistics")

    col1, col2 = st.columns(2)
    col1.metric("Total Faculty", total_faculty)
    col2.metric("Total Students", total_students)

    st.divider()

    today = date.today()

    # Faculty Attendance Summary
    st.subheader("Today's Faculty Attendance")

    cursor.execute("""
        SELECT
            COUNT(*) AS total,
            SUM(status = 'Present') AS present,
            SUM(status = 'Absent') AS absent,
            SUM(status = 'Late') AS late
        FROM Faculty_Attendance
        WHERE attendance_date = %s
    """, (today,))

    faculty_summary = cursor.fetchone()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Records", faculty_summary["total"] or 0)
    col2.metric("Present", faculty_summary["present"] or 0)
    col3.metric("Absent", faculty_summary["absent"] or 0)
    col4.metric("Late", faculty_summary["late"] or 0)

    # Faculty Attendance Details
    cursor.execute("""
        SELECT
            f.name AS Faculty,
            f.department AS Department,
            fa.status AS Status,
            fa.entry_time AS Entry_Time,
            fa.exit_time AS Exit_Time
        FROM Faculty_Attendance fa
        JOIN Faculty f ON fa.faculty_id = f.faculty_id
        WHERE fa.attendance_date = %s
        ORDER BY f.name
    """, (today,))

    faculty_records = cursor.fetchall()

    if faculty_records:
        st.dataframe(
            pd.DataFrame(faculty_records),
            use_container_width=True
        )
    else:
        st.info("No faculty attendance records for today.")

    st.divider()

    # Student Attendance Summary
    st.subheader("Today's Student Attendance")

    cursor.execute("""
        SELECT
            COUNT(*) AS total,
            SUM(status = 'Present') AS present,
            SUM(status = 'Absent') AS absent,
            SUM(status = 'Late') AS late
        FROM Attendance
        WHERE attendance_date = %s
    """, (today,))

    student_summary = cursor.fetchone()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Records", student_summary["total"] or 0)
    col2.metric("Present", student_summary["present"] or 0)
    col3.metric("Absent", student_summary["absent"] or 0)
    col4.metric("Late", student_summary["late"] or 0)

    # Student Attendance Details
    cursor.execute("""
        SELECT
            s.roll_no AS Roll_No,
            s.student_name AS Student,
            s.department AS Department,
            a.status AS Status,
            a.entry_time AS Entry_Time,
            a.exit_time AS Exit_Time
        FROM Attendance a
        JOIN Students s ON a.student_id = s.student_id
        WHERE a.attendance_date = %s
        ORDER BY s.student_name
    """, (today,))

    student_records = cursor.fetchall()

    if student_records:
        st.dataframe(
            pd.DataFrame(student_records),
            use_container_width=True
        )
    else:
        st.info("No student attendance records for today.")

except Exception as error:
    st.error(f"Error: {error}")

finally:
    if cursor:
        cursor.close()
    if db:
        db.close()
