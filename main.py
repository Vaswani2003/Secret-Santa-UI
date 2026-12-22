import streamlit as st

from app import theme
from app.pages import entry, form, status

st.set_page_config(page_title="Secret Santa", page_icon="🎅", layout="centered")
theme.apply_theme()

st.session_state.setdefault("step", "entry")
st.session_state.setdefault("access_token", None)

if st.session_state.step in ("home", "done") and not st.session_state.access_token:
    st.session_state.step = "entry"

step = st.session_state.step
if step in ("entry", "otp"):
    entry.render()
elif step == "home":
    form.home()
elif step == "done":
    status.thank_you()
