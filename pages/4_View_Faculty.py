
import streamlit as st
import pandas as pd
from database import get_connection

st.title("👨‍🏫 View Faculty")

# Login Check
if "user" not in st.session_state or st.session_state.user is None:
    st.error("Please login first!")
    st.stop()

# HOD Only Access
if st.session_state.user["role"] != "HOD":
    st.error("Only HOD can view faculty details!")
    st.stop()

st.subheader("Registered Faculty Details")

db = None
cursor = None

try:
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    query = """
    SELECT faculty_id, name, email, department, image_path
    FROM Faculty
    ORDER BY faculty_id
    """

    cursor.execute(query)
    faculty = cursor.fetchall()

    if faculty:
        df = pd.DataFrame(faculty)
        st.dataframe(df, use_container_width=True)
        st.success(f"Total Faculty: {len(faculty)}")
    else:
        st.info("No faculty registered yet.")

except Exception as error:
    st.error(f"Error: {error}")

finally:
    if cursor:
        cursor.close()
    if db:
        db.close()
