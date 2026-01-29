import streamlit as st
from utils.character import show_character

st.title("Emotional Safety Mode 💜")

show_character(mood="calm", size="xl")

st.success("It's okay to feel stuck. Let's slow down.")

st.markdown(
    """
    - No scores  
    - No wrong answers  
    - Just gentle learning  
    """
)

st.button("Take a short break 🌿")
st.button("Try again calmly ✨")
