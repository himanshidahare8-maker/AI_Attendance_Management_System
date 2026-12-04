
import streamlit as st
from database import get_connection

st.title("✏️ Update Faculty Details")

# Login Check
if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

# HOD Only Access
if st.session_state.user["role"] != "HOD":
    st.error("Only HOD can update faculty details!")
    st.stop()

db = get_connection()
cursor = db.cursor(dictionary=True)

try:
    cursor.execute(
        "SELECT faculty_id, name, email, department FROM Faculty ORDER BY faculty_id"
    )
    faculty_list = cursor.fetchall()

    if not faculty_list:
        st.info("No faculty registered yet.")
        st.stop()

    faculty_options = {
        f'{f["faculty_id"]} - {f["name"]} ({f["email"]})': f
        for f in faculty_list
    }

    selected = st.selectbox(
        "Select Faculty",
        list(faculty_options.keys())
    )

    faculty = faculty_options[selected]

    with st.form("update_faculty"):
        name = st.text_input("Faculty Name", value=faculty["name"] or "")
        email = st.text_input("Faculty Email", value=faculty["email"] or "")
        department = st.text_input(
            "Department", value=faculty["department"] or ""
        )

        submit = st.form_submit_button("Update Faculty")

    if submit:
        if name and email and department:
            cursor.execute(
                """
                UPDATE Faculty
                SET name=%s, email=%s, department=%s
                WHERE faculty_id=%s
                """,
                (name, email, department, faculty["faculty_id"])
            )
            db.commit()
            st.success("Faculty Details Updated Successfully!")
        else:
            st.warning("Please fill all fields.")

except Exception as error:
    db.rollback()
    st.error(f"Error: {error}")

finally:
    cursor.close()
    db.close()
