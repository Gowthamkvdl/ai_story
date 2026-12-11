
import streamlit as st
from story import generate_story

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="StoryCraft | AI Story Creator",
    page_icon="S",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main container */
.block-container {
    max-width: 850px;
    padding-top: 3rem;
    padding-bottom: 4rem;
}

/* Header */
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    letter-spacing: -1.5px;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #9CA3AF;
    font-size: 16px;
    margin-bottom: 35px;
}

/* Section heading */
.section-title {
    font-size: 25px;
    font-weight: 700;
    margin-bottom: 20px;
}

/* Generate button */
div.stButton > button {
    height: 50px;
    border-radius: 10px;
    font-weight: 650;
    transition: all 0.2s ease;
}

/* Story card */
.story-card {
    padding: 25px;
    border: 1px solid rgba(128,128,128,0.3);
    border-radius: 14px;
    margin-top: 20px;
    line-height: 1.8;
}

/* Divider */
hr {
    margin-top: 35px;
    margin-bottom: 35px;
}

/* Footer */
.footer {
    text-align: center;
    color: #9CA3AF;
    font-size: 13px;
    margin-top: 45px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="main-title">
    :material/auto_stories: StoryCraft
</div>
""")

st.markdown("""
<div class="subtitle">
    Where little imaginations become big adventures.
</div>
""", unsafe_allow_html=True)

st.divider()


# --------------------------------------------------
# STORY INPUT FORM
# --------------------------------------------------

st.markdown(
    '<div class="section-title">:material/edit_note: Create your story</div>',
    unsafe_allow_html=True
)

with st.form("story_form"):

    age = st.slider(
        ":material/child_care: Child's age",
        min_value=3,
        max_value=12,
        value=6
    )

    theme = st.selectbox(
        ":material/category: Choose a story theme",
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
        ":material/person: Main character",
        placeholder="A little rabbit"
    )

    length = st.selectbox(
        ":material/auto_stories: Story length",
        ["Short", "Medium", "Long"]
    )

    generate = st.form_submit_button(
        "Generate Story",
        icon=":material/auto_awesome:",
        use_container_width=True
    )


# --------------------------------------------------
# STORY GENERATION
# --------------------------------------------------

if generate:

    if not character.strip():
        st.warning("Please enter a main character.")

    else:

        with st.spinner("Creating your magical story..."):

            try:

                story = generate_story(
                    age=age,
                    theme=theme,
                    character=character.strip(),
                    length=length
                )

                if not story:
                    st.error("The AI returned an empty story.")

                else:

                    st.success("Your story is ready!")

                    st.markdown(
                        '<div class="story-card">',
                        unsafe_allow_html=True
                    )

                    st.markdown(story)

                    st.markdown(
                        '</div>',
                        unsafe_allow_html=True
                    )

                    # Download story
                    st.download_button(
                        label="Download Story",
                        data=story,
                        file_name="my_story.md",
                        mime="text/markdown",
                        icon=":material/download:",
                        use_container_width=True
                    )

            except Exception as e:

                st.error("Story generation failed.")
                st.exception(e)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    Made with imagination and AI · StoryCraft
</div>
""", unsafe_allow_html=True)
