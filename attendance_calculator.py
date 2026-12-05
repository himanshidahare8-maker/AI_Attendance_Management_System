
from datetime import date
from database import get_connection


def calculate_attendance(student_id, start_date, end_date):
    """
    Attendance rules:
    Present + Late = Present
    Only official Working days are counted.
    Missing records remain Pending, not automatically Absent.
    Future dates are excluded.
    """

    today = date.today()
    report_end = min(end_date, today)

    if start_date > report_end:
        return {
            "working_days": 0,
            "present_days": 0,
            "absent_days": 0,
            "pending_days": 0,
            "percentage": 0.0,
            "status": "No attendance period"
        }

    db = get_connection()

    if db is None:
        raise ConnectionError("MySQL database connection failed.")

    cursor = db.cursor(dictionary=True)

    try:
        # Count actual working days from Academic Calendar
        cursor.execute("""
            SELECT COUNT(*) AS total
            FROM Academic_Calendar
            WHERE day_type = 'Working'
              AND calendar_date BETWEEN %s AND %s
        """, (start_date, report_end))

        working_days = cursor.fetchone()["total"]

        if working_days == 0:
            raise ValueError(
                "Academic Calendar mein is date range ke "
                "working days available nahi hain."
            )

        # Count attendance only on official working days
        cursor.execute("""
            SELECT
                COUNT(DISTINCT CASE
                    WHEN LOWER(a.status) IN ('present', 'late')
                    THEN a.attendance_date
                END) AS present_days,

                COUNT(DISTINCT CASE
                    WHEN LOWER(a.status) = 'absent'
                    THEN a.attendance_date
                END) AS absent_days

            FROM Attendance a

            INNER JOIN Academic_Calendar c
                ON c.calendar_date = a.attendance_date
                AND c.day_type = 'Working'

            WHERE a.student_id = %s
              AND a.attendance_date BETWEEN %s AND %s
        """, (student_id, start_date, report_end))

        result = cursor.fetchone()

        present_days = result["present_days"] or 0
        absent_days = result["absent_days"] or 0

        # Missing attendance records are not automatically absent
        pending_days = working_days - present_days - absent_days

        percentage = round(
            (present_days / working_days) * 100, 2
        )

        return {
            "working_days": working_days,
            "present_days": present_days,
            "absent_days": absent_days,
            "pending_days": pending_days,
            "percentage": percentage,
            "status": (
                "Provisional"
                if pending_days > 0
                else "Final"
            )
        }

    finally:
        cursor.close()
        db.close()


def calculate_semester_attendance(student_id):
    db = get_connection()

    if db is None:
        raise ConnectionError("MySQL database connection failed.")

    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT start_date, end_date
            FROM Semester_Config
            ORDER BY semester_id DESC
            LIMIT 1
        """)

        semester = cursor.fetchone()

        if not semester:
            raise ValueError("Semester configuration not found.")

        return calculate_attendance(
            student_id,
            semester["start_date"],
            semester["end_date"]
        )

    finally:
        cursor.close()
        db.close()
