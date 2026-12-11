
import streamlit as st
from story import generate_story

st.set_page_config(
    page_title="StoryCraft | AI Story Creator",
    page_icon="S",
    layout="centered"
)

st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 38px;
        font-weight: 700;
        letter-spacing: -1px;
    }

    .subtitle {
        text-align: center;
        color: #9CA3AF;
        font-size: 16px;
        margin-bottom: 30px;
    }

    div.stButton > button {
        border-radius: 10px;
        font-weight: 600;
        height: 48px;
    }

    .story-card {
        padding: 24px;
        border: 1px solid rgba(128,128,128,0.25);
        border-radius: 14px;
        margin-top: 20px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">StoryCraft</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Where little imaginations become big adventures.</div>',
    unsafe_allow_html=True
)

st.divider()

st.subheader("Create your story")

age = st.slider(
    "Child's age",
    min_value=3,
    max_value=12,
    value=6
)

theme = st.selectbox(
    "Choose a story theme",
    [
        "Adventure",
        "Fantasy",
        "Friendship",
        "Animals",
        "Space",
        "Moral Story"
    ]
)

character = st.text_input(
    "Main character",
    placeholder="A little rabbit"
)

length = st.selectbox(
    "Story length",
    ["Short", "Medium", "Long"]
)

if st.button("Generate Story", use_container_width=True):

    if not character.strip():
        st.warning("Please enter a character!")

    else:
        with st.spinner("Creating your story..."):

            try:
                story = generate_story(
                    age, theme, character, length
                )

                st.success("Your story is ready!")

                st.markdown(
                    f'<div class="story-card">{story}</div>',
                    unsafe_allow_html=True
                )

            except Exception as e:
                st.error(f"Story generation failed: {str(e)}")
