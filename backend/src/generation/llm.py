
from google import genai
from google.genai import errors, types

# Import API key and model
from src.utils.config import (
    GEMINI_API_KEY,
    GEMINI_MODEL
)

# Initialize Gemini client
client = genai.Client(
    api_key=GEMINI_API_KEY
)

# A new parameter temperature is added to the function - If we dont specify temperature = 0.0 it takes 0.0 as default 
def generate_response(prompt, temperature=0.0):

    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=temperature
            )
        )

        # Return the complete response object
        return response

    except errors.ServerError as e:
        print("Gemini server is temporarily unavailable.")
        print("Please try again later.")
        print("Error:", e)
        return None

    except errors.APIError as e:
        print("Gemini API error:", e)
        return None
