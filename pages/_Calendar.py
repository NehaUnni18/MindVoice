import streamlit as st
import datetime

st.title("🗓️ Calendar")

# Initialize if not present
if "selected_date" not in st.session_state:
    st.session_state.selected_date = datetime.date.today()

# Date picker
selected_date = st.date_input("Pick a date", st.session_state.selected_date)

# Save to session state
st.session_state.selected_date = selected_date

st.success(f"Selected date saved: {st.session_state.selected_date}")

