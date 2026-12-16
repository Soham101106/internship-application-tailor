
def track_token_usage(response):

    usage = response.usage_metadata

    if usage is None:
        print("Token usage information unavailable.")
        return

    input_tokens = usage.prompt_token_count or 0
    output_tokens = usage.candidates_token_count or 0
    total_tokens = usage.total_token_count or 0

    print("\n========== TOKEN USAGE ==========")

    print(f"Input Tokens:  {input_tokens}")
    print(f"Output Tokens: {output_tokens}")
    print(f"Total Tokens:  {total_tokens}")

    print("=================================")

# Extract the metadata and divide it into 3 different parts - input, output and total