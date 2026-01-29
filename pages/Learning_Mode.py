import streamlit as st
from utils.character import show_character

st.title("Learning Mode 🎮")

st.markdown("### How are you feeling?")

mood = st.radio(
    "",
    ["happy", "thinking", "calm", "proud"],
    horizontal=True
)

show_character(mood=mood, size="lg")

st.markdown("---")
st.info("What is 2 + 3 ?")

st.button("4")
st.button("5")
st.button("6")

st.caption("Take your time. No pressure 😊")
