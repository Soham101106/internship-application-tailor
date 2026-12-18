
import tiktoken


def count_tokens(text):
    # get_encoding - Selects a tokenizer
    encoding = tiktoken.get_encoding("cl100k_base")

    # encoding - Converts text into token IDs
    tokens = encoding.encode(text)

    # Display Token IDs
    print("Token IDs:", tokens)

    # Display Individual Tokens
    print("\nIndividual Tokens:")
    for token in tokens:
        print(encoding.decode([token]))

    print("\nCharacter Count:", len(text))
    print("Word Count:", len(text.split()))
    print("Token Count:", len(tokens))

    # len() - Counts the resulting tokens
    return len(tokens)


if __name__ == "__main__":

    sample_text = """
    I am building an AI-powered Internship Application Tailor
    using Python, Gemini API, embeddings and RAG.
    """

    total = count_tokens(sample_text)

    print("\nOriginal Text:")
    print(sample_text)

    print("\nToken Count:", total)
