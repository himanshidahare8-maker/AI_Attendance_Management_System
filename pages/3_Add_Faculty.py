
import streamlit as st
from database import get_connection
from werkzeug.security import generate_password_hash

st.title("👨‍🏫 Add Faculty")

if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

if st.session_state.user["role"] != "HOD":
    st.error("Only HOD can add faculty!")
    st.stop()

st.subheader("Faculty Registration")

with st.form("faculty_form"):
    name = st.text_input("Faculty Name")
    email = st.text_input("Faculty Email")
    department = st.text_input("Department")
    password = st.text_input("Password", type="password")

    submit = st.form_submit_button("Add Faculty")

if submit:
    if name and email and department and password:
        db = None
        cursor = None

        try:
            password_hash = generate_password_hash(password)

            db = get_connection()
            cursor = db.cursor()

            query = """
            INSERT INTO Faculty
            (name, email, password_hash, image_path, department)
            VALUES (%s, %s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (name, email, password_hash, None, department)
            )

            db.commit()
            st.success("Faculty Added Successfully!")

        except Exception as error:
            if db:
                db.rollback()
            st.error(f"Error: {error}")

        finally:
            if cursor:
                cursor.close()
            if db:
                db.close()

    else:
        st.warning("Please fill all fields.")
