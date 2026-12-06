
import streamlit as st
from auth import login_user

st.set_page_config(
    page_title="AI Attendance System",
    page_icon="🎓",
    layout="wide"
)

st.markdown("""
<style>

/* All normal buttons */
div.stButton > button,
div.stDownloadButton > button,
div[data-testid="stFormSubmitButton"] > button {

    background-color: #102A56 !important;
    color: #FFFFFF !important;
    border: 1px solid #102A56 !important;
    border-radius: 8px !important;
}

/* Button ke andar ka poora text white */
div.stButton > button *,
div.stDownloadButton > button *,
div[data-testid="stFormSubmitButton"] > button * {
    color: #FFFFFF !important;
}

/* Button hover */
div.stButton > button:hover,
div.stDownloadButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {

    background-color: #1B4278 !important;
    color: #FFFFFF !important;
    border: 1px solid #1B4278 !important;
}

/* Button focus */
div.stButton > button:focus,
div.stDownloadButton > button:focus,
div[data-testid="stFormSubmitButton"] > button:focus {
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SESSION ----------------

if "user" not in st.session_state:
    st.session_state.user = None


# ---------------- GLOBAL PROJECT THEME ----------------

st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background: linear-gradient(135deg, #dceeff, #f3f8ff);
    color: #183b63;
}

/* MAIN CONTENT */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1250px;
}

/* HEADINGS */
h1, h2, h3, h4, h5 {
    color: #183b63 !important;
    font-weight: 700;
}

/* NORMAL TEXT */
.stApp p,
.stApp label {
    color: #294d70;
}

/* SIDEBAR DARK BLUE */
section[data-testid="stSidebar"] {
    background: #183b63 !important;
    border-right: 1px solid #102b49;
}

/* SIDEBAR TEXT */
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {
    color: #ffffff !important;
}

/* SIDEBAR NAVIGATION */
section[data-testid="stSidebar"] [data-testid="stNavLink"] {
    background: transparent;
    border-radius: 9px;
    color: #ffffff !important;
}

section[data-testid="stSidebar"] [data-testid="stNavLink"] p {
    color: #ffffff !important;
}

/* SIDEBAR SELECTED PAGE */
section[data-testid="stSidebar"] [aria-current="page"] {
    background: #397eae !important;
    border-radius: 9px;
}

/* SIDEBAR BUTTON */
section[data-testid="stSidebar"] .stButton button {
    background: #ffffff;
    color: #183b63 !important;
    border: none;
    border-radius: 20px;
    font-weight: 700;
}

/* WHITE CARDS */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff;
    border: 1px solid #d6e7f5;
    border-radius: 15px;
    padding: 15px;
    box-shadow: 0 5px 18px rgba(24, 59, 99, 0.08);
}

/* METRIC CARDS */
div[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #d6e7f5;
    border-radius: 12px;
    padding: 15px;
}

div[data-testid="stMetricLabel"] {
    color: #355674 !important;
}

div[data-testid="stMetricValue"] {
    color: #183b63 !important;
}

/* BUTTONS */
.stButton button,
.stDownloadButton button,
.stFormSubmitButton button {
    background: #183b63 !important;
    color: #ffffff !important;
    border: 1px solid #183b63 !important;
    border-radius: 22px !important;
    font-weight: 600 !important;
    min-height: 40px;
}

.stButton button:hover,
.stDownloadButton button:hover,
.stFormSubmitButton button:hover {
    background: #285d88 !important;
    color: #ffffff !important;
}

/* INPUT FIELDS */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stTimeInput input,
.stTextArea textarea {
    background: #ffffff !important;
    color: #183b63 !important;
    border: 1px solid #b8cbdc !important;
    border-radius: 9px !important;
}

/* SELECT BOX */
.stSelectbox div[data-baseweb="select"] > div,
.stMultiSelect div[data-baseweb="select"] > div {
    background: #ffffff !important;
    border-radius: 9px !important;
}

/* SELECTED VALUE */
.stSelectbox div[data-baseweb="select"] span,
.stMultiSelect div[data-baseweb="select"] span {
    color: #183b63 !important;
}

/* CHECKBOX */
.stCheckbox label {
    color: #183b63 !important;
}

/* RADIO BUTTON */
.stRadio label {
    color: #183b63 !important;
}

/* DATAFRAME */
div[data-testid="stDataFrame"],
div[data-testid="stTable"] {
    background: #ffffff !important;
    border: 1px solid #d6e7f5;
    border-radius: 12px;
    overflow: hidden;
}

/* FORMS */
[data-testid="stForm"] {
    background: #ffffff;
    border: 1px solid #d6e7f5;
    border-radius: 14px;
    padding: 18px;
}

/* ALERTS */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* TABS */
.stTabs [data-baseweb="tab"] {
    color: #183b63 !important;
    font-weight: 600;
}

/* EXPANDER */
.streamlit-expanderHeader {
    background: #ffffff;
    color: #183b63 !important;
    border-radius: 10px;
}

/* FILE UPLOADER */
[data-testid="stFileUploader"] {
    background: #ffffff;
    border: 1px dashed #8eacc7;
    border-radius: 12px;
    padding: 10px;
}

/* LOGIN DESIGN */
.main-title {
    text-align: center;
    color: #183b63;
    font-size: 32px;
    font-weight: 700;
    margin-bottom: 5px;
}

.sub-title {
    text-align: center;
    color: #52718e;
    font-size: 15px;
    margin-bottom: 30px;
}

.illustration {
    background: linear-gradient(145deg, #e7f4ff, #c9e7ff);
    border-radius: 18px;
    padding: 35px 20px;
    text-align: center;
    min-height: 340px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    color: #183b63;
}

.illustration-icon {
    font-size: 90px;
    margin-bottom: 15px;
}

.illustration h2 {
    color: #183b63 !important;
    font-size: 23px;
}

.illustration p {
    color: #355674 !important;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- LOGIN PAGE ----------------

def login_page():

    st.markdown(
        '<div class="main-title">🎓 Attendance Management System</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">AI-Based Faculty & Student Attendance Portal</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):

        col1, col2 = st.columns([1.15, 1], gap="large")

        with col1:

            st.markdown("""
            <div class="illustration">
                <div class="illustration-icon">🖥️</div>
                <h2>Smart Attendance</h2>
                <p>
                    AI-Based Student and Faculty
                    Attendance Management System
                </p>
                <div style="font-size:45px; margin-top:20px;">
                    👨‍🎓 &nbsp; 📷 &nbsp; 📊
                </div>
            </div>
            """, unsafe_allow_html=True)

        with col2:

            st.markdown(
                "<h2 style='text-align:center;color:#183b63;'>LOGIN</h2>",
                unsafe_allow_html=True
            )

            role = st.selectbox(
                "Select Your Role",
                ["HOD", "Faculty"]
            )

            email = st.text_input(
                "Email Address",
                placeholder="Enter your email"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password"
            )

            if st.button("Login", use_container_width=True):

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


# ---------------- LOGOUT ----------------

def logout():

    st.session_state.user = None
    st.rerun()


# ---------------- NAVIGATION ----------------

user = st.session_state.user


# ---------------- LOGIN: HIDE SIDEBAR ----------------

if user is None:

    login_navigation = st.navigation(
        [
            st.Page(
                login_page,
                title="Login",
                icon="🔐",
                default=True
            )
        ],
        position="hidden"
    )

    login_navigation.run()


# ---------------- FACULTY NAVIGATION ----------------

elif user["role"] == "Faculty":

    faculty_pages = [

        st.Page("pages/19_Faculty_Dashboard.py",
                title="Faculty Dashboard", icon="🏠"),

        st.Page("pages/1_Student_Registration.py",
                title="Student Registration", icon="➕"),

        st.Page("pages/2_View_Students.py",
                title="View Students", icon="👨‍🎓"),

        st.Page("pages/10_Update_Student.py",
                title="Update Student", icon="✏️"),

        st.Page("pages/11_Delete_Student.py",
                title="Delete Student", icon="🗑️"),

        st.Page("pages/15_Add_Student_Attendance.py",
                title="Add Student Attendance", icon="📝"),

        st.Page("pages/12_View_Student_Attendance.py",
                title="View Student Attendance", icon="📋"),

        st.Page("pages/13_Update_Student_Attendance.py",
                title="Update Student Attendance", icon="✏️"),

        st.Page("pages/14_Delete_Student_Attendance.py",
                title="Delete Student Attendance", icon="🗑️"),

        st.Page("pages/16_Student_Attendance_History.py",
                title="Student Attendance History", icon="📊")
    ]

    st.sidebar.title("Faculty Panel")
    st.sidebar.write(f"Welcome, {user['name']}")

    if st.sidebar.button("Logout"):
        logout()

    navigation = st.navigation(
        faculty_pages,
        position="sidebar"
    )

    navigation.run()


# ---------------- HOD NAVIGATION ----------------

elif user["role"] == "HOD":

    hod_pages = [

        st.Page("pages/20_HOD_Dashboard.py",
                title="HOD Dashboard", icon="🏠"),

        st.Page("pages/3_Add_Faculty.py",
                title="Add Faculty", icon="➕"),

        st.Page("pages/4_View_Faculty.py",
                title="View Faculty", icon="👨‍🏫"),

        st.Page("pages/5_Update_Faculty.py",
                title="Update Faculty", icon="✏️"),

        st.Page("pages/6_Delete_Faculty.py",
                title="Delete Faculty", icon="🗑️"),

        st.Page("pages/17_Add_Faculty_Attendance.py",
                title="Add Faculty Attendance", icon="📝"),

        st.Page("pages/7_View_Faculty_Attendance.py",
                title="View Faculty Attendance", icon="📋"),

        st.Page("pages/8_Update_Faculty_Attendance.py",
                title="Update Faculty Attendance", icon="✏️"),

        st.Page("pages/9_Delete_Faculty_Attendance.py",
                title="Delete Faculty Attendance", icon="🗑️"),

        st.Page("pages/18_Faculty_Attendance_History.py",
                title="Faculty Attendance History", icon="📊"),

        st.Page("pages/1_Student_Registration.py",
                title="Student Registration", icon="➕"),

        st.Page("pages/2_View_Students.py",
                title="View Students", icon="👨‍🎓"),

        st.Page("pages/10_Update_Student.py",
                title="Update Student", icon="✏️"),

        st.Page("pages/11_Delete_Student.py",
                title="Delete Student", icon="🗑️"),

        st.Page("pages/15_Add_Student_Attendance.py",
                title="Add Student Attendance", icon="📝"),

        st.Page("pages/12_View_Student_Attendance.py",
                title="View Student Attendance", icon="📋"),

        st.Page("pages/13_Update_Student_Attendance.py",
                title="Update Student Attendance", icon="✏️"),

        st.Page("pages/14_Delete_Student_Attendance.py",
                title="Delete Student Attendance", icon="🗑️"),

        st.Page("pages/16_Student_Attendance_History.py",
                title="Student Attendance History", icon="📊"),

        st.Page("pages/21_Academic_Calendar.py",
                title="Academic Calendar", icon="📅")
    ]

    st.sidebar.title("HOD Control Panel")
    st.sidebar.write(f"Welcome, {user['name']}")

    if st.sidebar.button("Logout"):
        logout()

    navigation = st.navigation(
        hod_pages,
        position="sidebar"
    )

    navigation.run()
