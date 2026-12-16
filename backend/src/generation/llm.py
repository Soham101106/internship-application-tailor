from google import genai
from google.genai import errors
# Import the API key and the modelto be used
from src.utils.config import (
    GEMINI_API_KEY,
    GEMINI_MODEL
)
# get the API key
client = genai.Client(
    api_key=GEMINI_API_KEY
)


def generate_response(prompt):
 # content gives the prompt to the model and response stores the generated response
    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )
# now we return the entire object instead of response.text which returned only the response
        return response

    except errors.ServerError as e:
        print("Gemini server is temporarily unavailable.")
        print("Please try again later.")
        print("Error:", e)
        return None

    except errors.APIError as e:
        print("Gemini API error:", e)
        return None