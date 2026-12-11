import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv("GEMINI_MODEL")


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
