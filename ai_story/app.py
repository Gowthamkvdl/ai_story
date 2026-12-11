
import streamlit as st
from story import generate_story

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="StoryCraft | AI Story Creator",
    page_icon="S",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.block-container {
    max-width: 850px;
    padding-top: 3rem;
    padding-bottom: 4rem;
}

.main-heading {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    letter-spacing: -1.5px;
}

.subtitle {
    text-align: center;
    color: #9CA3AF;
    font-size: 16px;
}

.section-heading {
    font-size: 25px;
    font-weight: 700;
    margin-bottom: 10px1
}

div.stButton > button,
div.stFormSubmitButton > button {
    height: 50px;
    border-radius: 10px;
    font-weight: 600;
}

.story-card {
    padding: 25px;
    border: 1px solid rgba(128,128,128,0.3);
    border-radius: 14px;
    margin-top: 20px;
    line-height: 1.8;
}

.footer {
    text-align: center;
    color: #9CA3AF;
    font-size: 13px;
    margin-top: 45px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SESSION STATE
# ==================================================

if "stories" not in st.session_state:
    st.session_state.stories = []


# HEADER

st.markdown(
    """
    <div style="text-align:center; padding: 10px 0;">
        <h1 style="
            font-size: 42px;
            font-weight: 800;
            letter-spacing: -1.5px;
            margin: 0;
        ">
            StoryCraft
        </h1>
        <p style="
            color: #9CA3AF;
            font-size: 16px;
            margin-top: 0px;
        ">
            Where little imaginations become big adventures.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()


# ==================================================
# STORY INPUT FORM
# ==================================================

st.markdown("### :material/edit_note: Create your story")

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


# ==================================================
# GENERATE STORY
# ==================================================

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

                    st.session_state.stories.insert(
                        0,
                        {
                            "age": age,
                            "theme": theme,
                            "character": character,
                            "length": length,
                            "story": story
                        }
                    )

                    st.success("Your story is ready!")

            except Exception as e:

                st.error("Story generation failed.")
                st.exception(e)


# ==================================================
# DISPLAY LATEST STORY
# ==================================================

if st.session_state.stories:

    latest = st.session_state.stories[0]

    st.divider()

    st.markdown("### :material/menu_book: Your Story")

    st.caption(
        f"Age {latest['age']} · "
        f"{latest['theme']} · "
        f"{latest['length']}"
    )

    with st.container(border=True):

        st.markdown(latest["story"])

    st.download_button(
        label="Download Story",
        data=latest["story"],
        file_name="storycraft_story.md",
        mime="text/markdown",
        icon=":material/download:",
        use_container_width=True
    )


# ==================================================
# STORY HISTORY
# ==================================================

if len(st.session_state.stories) > 1:

    st.divider()

    st.markdown("### :material/history: Previous Stories")

    for index, item in enumerate(
        st.session_state.stories[1:],
        start=1
    ):

        with st.expander(
            f"{item['character']} · {item['theme']}"
        ):

            st.markdown(item["story"])

            st.download_button(
                "Download",
                data=item["story"],
                file_name=f"story_{index}.md",
                key=f"download_{index}"
            )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown(
    '<div class="footer">'
    'StoryCraft · Powered by Generative AI'
    '</div>',
    unsafe_allow_html=True
)
