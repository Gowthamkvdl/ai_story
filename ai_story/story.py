import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

def get_secret(key, default=None):
    try:
        return st.secrets[key]
    except Exception:
        return os.getenv(key, default)

api_key = get_secret("GEMINI_API_KEY")
MODEL = get_secret("GEMINI_MODEL", "gemini-2.5-flash-lite")

if not api_key:
    raise ValueError("Gemini API key is missing")

client = genai.Client(api_key=api_key)


def generate_story(age, theme, character, length):

    prompt = f"""
    You are a creative children's story writer.

    Create an engaging and age-appropriate story.

    Child's age: {age}
    Story theme: {theme}
    Main character: {character}
    Story length: {length}

    Instructions:
    1. Use simple language suitable for the child's age.
    2. Make the story interesting and imaginative.
    3. Include a positive message.
    4. Avoid violence, frightening scenes and inappropriate content.
    5. Give the story a creative title.
    6. End with a clear moral.

    Format:

    Title:
    Story:
    Moral:
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text
