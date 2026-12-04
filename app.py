
import streamlit as st
from auth import login_user

st.set_page_config(
    page_title="AI Attendance System",
    page_icon="🎓",
    layout="centered"
)

# Initialize Session
if "user" not in st.session_state:
    st.session_state.user = None

# Hide Sidebar Before Login
if st.session_state.user is None:
    st.markdown("""
        <style>
        [data-testid="stSidebarNav"] {
            display: none;
        }
        </style>
    """, unsafe_allow_html=True)

st.title("🎓 AI Attendance Management System")
st.write("College Faculty & Student Attendance Portal")

# LOGIN PAGE
if st.session_state.user is None:

    st.subheader("Login")

    role = st.selectbox(
        "Select Your Role",
        ["HOD", "Faculty"]
    )

    email = st.text_input("Email Address")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        if email and password:

            user = login_user(email.strip(), password, role)

            if user:

                st.session_state.user = {
                    "role": role,
                    "name": user["name"],
                    "email": user["email"],
                    "faculty_id": user.get("faculty_id") if role == "Faculty" else None,
                    "hod_id": user.get("hod_id") if role == "HOD" else None
                }

                st.success("Login Successful!")
                st.rerun()

            else:
                st.error("Invalid Email or Password!")

        else:
            st.warning("Please enter Email and Password.")

# AFTER LOGIN
else:

    user = st.session_state.user

    st.success(f"Welcome, {user['name']}!")

    st.subheader(f"{user['role']} Dashboard")

    if user["role"] == "HOD":
        st.write("Welcome to HOD Control Panel.")

    else:
        st.write("Welcome to Faculty Portal.")

    if st.button("Logout"):

        st.session_state.user = None
        st.rerun()
