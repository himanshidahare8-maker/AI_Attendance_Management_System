
import streamlit as st
from database import get_connection
import pandas as pd

st.title("👨‍🎓 Registered Students")

if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

if st.session_state.user["role"] not in ["HOD", "Faculty"]:
    st.error("Unauthorized Access!")
    st.stop()

db = get_connection()

if db:
    query = """
    SELECT student_id, roll_no, student_name,
           email, department, semester
    FROM Students
    ORDER BY student_id
    """

    df = pd.read_sql(query, db)
    db.close()

    st.subheader(f"Total Registered Students: {len(df)}")
    st.dataframe(df, use_container_width=True)
else:
    st.error("Database connection failed!")
