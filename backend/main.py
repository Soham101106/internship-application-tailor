from src.generation.llm import generate_response

def main():

    prompt = """
    You are an AI career assistant.

    Explain how Machine Learning projects
    can help a student secure an internship.

    Keep your answer under 100 words.
    """

    print("Connecting to Gemini...\n")

    response = generate_response(prompt)
# return none indicates no valid respose was obtained
    if response is None:
        return

    print("Gemini Response:\n")
    print(response)


if __name__ == "__main__":
    main()