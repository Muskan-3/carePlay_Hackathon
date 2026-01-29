import streamlit as st

def show_character(mood="happy", size="lg"):
    faces = {
        "happy": "😊",
        "thinking": "🤔",
        "calm": "😌",
        "supportive": "🥰",
        "proud": "🤩"
    }

    sizes = {
        "sm": "60px",
        "md": "90px",
        "lg": "120px",
        "xl": "150px"
    }

    face = faces.get(mood, "😊")
    font_size = sizes.get(size, "120px")

    st.markdown(
        f"""
        <div style="
            text-align:center;
            font-size:{font_size};
            filter: drop-shadow(0 0 20px rgba(255,200,0,0.6));
        ">
            {face}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        "<div style='text-align:center;font-size:22px;'>✨ ⭐ 💫</div>",
        unsafe_allow_html=True
    )
