
import streamlit as st
from story import generate_story

st.set_page_config(
    page_title="AI Story Creator",
    page_icon="",
    layout="centered"
)

st.title("AI Story Creator")
st.write("Create magical stories for little imaginations!")

st.divider()

age = st.slider(
    "Child's age",
    min_value=3,
    max_value=12,
    value=6
)

theme = st.selectbox(
    "Choose a story theme",
    ["Adventure", "Fantasy", "Friendship",
     "Animals", "Space", "Moral Story"]
)

character = st.text_input(
    "Main character",
    placeholder="A little rabbit"
)

length = st.selectbox(
    "Story length",
    ["Short", "Medium", "Long"]
)

if st.button("Generate My Story", use_container_width=True):

    if not character.strip():
        st.warning("Please enter a character!")
    else:
        with st.spinner("Creating your magical story..."):

            try:
                story = generate_story(
                    age, theme, character, length
                )

                st.success("Your story is ready!")

                st.markdown(story)

            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.exception(e)

