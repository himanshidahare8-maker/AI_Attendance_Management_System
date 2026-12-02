
import streamlit as st
from auth import login_user

st.set_page_config(
    page_title="AI Attendance System",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 AI Attendance Management System")
st.write("College Faculty & Student Attendance Portal")

if "user" not in st.session_state:
    st.session_state.user = None

if st.session_state.user is None:

    st.subheader("Login")

    role = st.selectbox("Select Your Role", ["HOD", "Faculty"])
    email = st.text_input("Email Address")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if email and password:
            user = login_user(email, password, role)

            if user:
                st.session_state.user = {
                    "role": role,
                    "name": user["name"],
                    "email": user["email"]
                }
                st.rerun()
            else:
                st.error("Invalid Email or Password!")
        else:
            st.warning("Please enter Email and Password.")

else:
    user = st.session_state.user

    st.success(f"Welcome, {user['name']}!")
    st.subheader(f"{user['role']} Dashboard")

    if st.button("Logout"):
        st.session_state.user = None
        st.rerun()
