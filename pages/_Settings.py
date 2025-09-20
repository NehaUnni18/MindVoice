import streamlit as st

st.title("⚙️ Settings")

# Initialize theme state if not set
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

# Toggle switch
dark_mode = st.checkbox("Enable Dark Mode", value=st.session_state.dark_mode)

# Save to session state
st.session_state.dark_mode = dark_mode
