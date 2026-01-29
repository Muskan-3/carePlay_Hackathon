import streamlit as st
from utils.character import show_character

def load_css():
    with open("styles/styles.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

st.markdown("<h1 style='text-align:center;'>CarePlay</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align:center;'>Learn with care, not pressure 💜</h3>", unsafe_allow_html=True)

show_character(mood="happy", size="xl")

st.markdown(
    "<div style='text-align:center;' class='badge'>Emotion-Aware Learning</div>",
    unsafe_allow_html=True
)

st.markdown("## Pick a subject to start 🌈")

col1, col2 = st.columns(2)

with col1:
    st.markdown("<div class='card'><h3>🔢 Math</h3><p>Numbers & Fun</p></div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='card'><h3>📘 English</h3><p>Words & Stories</p></div>", unsafe_allow_html=True)

st.markdown("---")
st.markdown("🌟 *A learning game that reacts to how you feel, not how you score*")
