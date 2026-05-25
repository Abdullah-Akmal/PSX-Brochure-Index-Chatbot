import os
import time
from pathlib import Path

from dotenv import load_dotenv
from google.genai import Client


# Absolute path to project root .env
BASE_DIR = Path(__file__).resolve().parents[3]

ENV_PATH = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_PATH)


client = Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def ask_gemini(prompt, retries=3):

    for attempt in range(retries):

        try:

            response = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=prompt
            )

            return response.text

        except Exception as e:

            print(f"\nGemini Error: {e}")

            if attempt < retries - 1:

                print("Retrying...\n")

                time.sleep(5)

            else:

                return (
                    "The AI service is currently overloaded. "
                    "Please try again later."
                )