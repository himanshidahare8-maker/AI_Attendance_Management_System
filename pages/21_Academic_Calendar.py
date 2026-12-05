
import streamlit as st
import pandas as pd
from datetime import date
from database import get_connection

st.set_page_config(page_title="Academic Calendar", page_icon="📅")

# Login and role check
if "user" not in st.session_state or st.session_state.user is None:
    st.warning("Please login first.")
    st.stop()

if st.session_state.user["role"] != "HOD":
    st.error("Only HOD can manage Academic Calendar.")
    st.stop()

st.title("📅 Academic Calendar Management")
st.write("Manage college working days and holidays.")

# Add Calendar Entry
st.subheader("Add Working Day / Holiday")

with st.form("calendar_form"):
    calendar_date = st.date_input("Select Date", value=date.today())

    day_type = st.selectbox(
        "Select Day Type",
        ["Working", "Holiday"]
    )

    description = st.text_input(
        "Description",
        placeholder="Example: Regular College Day / Diwali Holiday"
    )

    submit = st.form_submit_button("Save Calendar Entry")

    if submit:
        db = get_connection()

        if db:
            cursor = db.cursor()

            try:
                query = """
                    INSERT INTO Academic_Calendar
                    (calendar_date, day_type, description)
                    VALUES (%s, %s, %s)
                """

                cursor.execute(
                    query,
                    (calendar_date, day_type, description.strip())
                )

                db.commit()
                st.success("Calendar entry saved successfully!")

            except Exception as e:
                db.rollback()
                if "Duplicate entry" in str(e):
                    st.error("This date already exists in Academic Calendar.")
                else:
                    st.error(f"Database Error: {e}")

            finally:
                cursor.close()
                db.close()

# Display Calendar
st.divider()
st.subheader("Academic Calendar Records")

db = get_connection()

if db:
    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT calendar_id, calendar_date, day_type, description
            FROM Academic_Calendar
            ORDER BY calendar_date DESC
        """)

        records = cursor.fetchall()

        if records:
            df = pd.DataFrame(records)
            st.dataframe(df, use_container_width=True)

            st.write(f"Total Calendar Entries: {len(records)}")

            # Delete Entry
            st.subheader("Delete Calendar Entry")

            selected_id = st.selectbox(
                "Select Calendar ID",
                [r["calendar_id"] for r in records]
            )

            if st.button("Delete Selected Entry"):
                cursor.execute(
                    "DELETE FROM Academic_Calendar WHERE calendar_id = %s",
                    (selected_id,)
                )
                db.commit()
                st.success("Calendar entry deleted successfully!")
                st.rerun()

        else:
            st.info("No calendar entries found. Add your first entry.")

    except Exception as e:
        st.error(f"Error: {e}")

    finally:
        cursor.close()
        db.close()
