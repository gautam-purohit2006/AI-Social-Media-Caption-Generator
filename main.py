
import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: API key not found in .env file.")
    raise SystemExit(1)

client = genai.Client(api_key=api_key)


def generate_caption(topic, tone="upbeat"):

    if not topic.strip():
        raise ValueError("Topic cannot be empty.")

    prompt = f"""
    Generate 3 different short Instagram captions
    about: {topic}

    Tone: {tone}

    Make each caption creative and engaging.
    """

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    return response.text


while True:

    topic = input("\nEnter topic (or quit): ").strip()

    if topic.lower() == "quit":
        print("Thank you for using AI Caption Generator!")
        break

    try:
        captions = generate_caption(topic)
        print("\nAI Generated Captions:\n")
        print(captions)

    except ValueError as e:
        print("Input Error:", e)

    except Exception as e:
        print("Something went wrong. Please check your API key or internet connection.")
        print("Error:", e)

    time.sleep(1)
