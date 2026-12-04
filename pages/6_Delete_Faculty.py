
import streamlit as st
from database import get_connection

st.title("🗑️ Delete Faculty")

# Login Check
if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

# HOD Only Access
if st.session_state.user["role"] != "HOD":
    st.error("Only HOD can delete faculty!")
    st.stop()

db = None
cursor = None

try:
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT faculty_id, name, email, department
        FROM Faculty
        ORDER BY faculty_id
    """)

    faculty_list = cursor.fetchall()

    if not faculty_list:
        st.info("No faculty available.")
        st.stop()

    options = {
        f'{f["faculty_id"]} - {f["name"]} ({f["email"]})': f
        for f in faculty_list
    }

    selected = st.selectbox(
        "Select Faculty to Delete",
        list(options.keys())
    )

    faculty = options[selected]

    st.write("**Faculty Name:**", faculty["name"])
    st.write("**Email:**", faculty["email"])
    st.write("**Department:**", faculty["department"])

    confirm = st.checkbox("I confirm that I want to delete this faculty.")

    if st.button("Delete Faculty", type="primary"):
        if not confirm:
            st.warning("Please confirm before deleting.")
        else:
            faculty_id = faculty["faculty_id"]

            cursor.execute(
                "SELECT COUNT(*) AS total FROM Faculty_Attendance WHERE faculty_id=%s",
                (faculty_id,)
            )
            attendance_count = cursor.fetchone()["total"]

            cursor.execute(
                "SELECT COUNT(*) AS total FROM Attendance_Changes WHERE changed_by=%s",
                (faculty_id,)
            )
            changes_count = cursor.fetchone()["total"]

            if attendance_count > 0 or changes_count > 0:
                st.error(
                    "Cannot delete this faculty because attendance history "
                    "or change records are linked to this account."
                )
            else:
                cursor.execute(
                    "DELETE FROM Faculty WHERE faculty_id=%s",
                    (faculty_id,)
                )
                db.commit()
                st.success("Faculty Deleted Successfully!")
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
