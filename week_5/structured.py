from common.runtime import ActivityError, client, timed


def generate(label, instructions, text, schema):
    with timed(f"OpenAI {label}"):
        response = client().responses.parse(
            model="gpt-4o-mini", temperature=0, instructions=instructions,
            input=text, text_format=schema,
        )
    if response.output_parsed is None:
        raise ActivityError(f"No usable result for {label}.")
    return response.output_parsed
