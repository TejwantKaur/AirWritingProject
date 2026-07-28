import streamlit as st
from navbar import navbar

st.set_page_config(
    page_title="AIGen Write",
    page_icon="✍️",
    layout="wide"
)

# INITIAL PAGE
if "page" not in st.session_state:
    st.session_state.page = "Home"

# NAVBAR
navbar()

# ROUTING
if st.session_state.page == "Home":
    from views.home import render_home

    render_home()

elif st.session_state.page == "Kids":
    from views.kids import render_kids

    render_kids()

elif st.session_state.page == "TV":
    from views.tv import render_tv

    render_tv()
