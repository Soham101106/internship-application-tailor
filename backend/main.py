
from src.generation.llm import generate_response
from src.utils.token_tracker import track_token_usage


prompt = """
You are a career advisor.

Explain why building Machine Learning projects
is important for securing an internship.

Suggest practical ways students can demonstrate
their technical abilities to recruiters.

Keep your answer under 100 words.
"""


def main():

    print("\n========== TEMPERATURE 0 ==========\n")

    response_low = generate_response(
        prompt,
        temperature=0.0
    )

    if response_low is not None:
        print(response_low.text)
        track_token_usage(response_low)

    print("\n========== TEMPERATURE 0.8 ==========\n")

    response_high = generate_response(
        prompt,
        temperature=0.8
    )

    if response_high is not None:
        print(response_high.text)
        track_token_usage(response_high)


if __name__ == "__main__":
    main()


# return none indicates no valid respose was obtained