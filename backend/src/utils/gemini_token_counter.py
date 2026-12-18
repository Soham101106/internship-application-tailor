
from google import genai
from src.utils.config import GEMINI_API_KEY, GEMINI_MODEL

# Create Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


def count_gemini_tokens(text):

    # Gemini's native token counting
    response = client.models.count_tokens(
        model=GEMINI_MODEL,
        contents=text
    )

    return response.total_tokens


if __name__ == "__main__":

    sample_text = """
    I am building an AI-powered Internship Application Tailor
    using Python, Gemini API, embeddings and RAG.
    """

    total = count_gemini_tokens(sample_text)

    print("Original Text:")
    print(sample_text)

    print("\nGemini Native Token Count:", total)
