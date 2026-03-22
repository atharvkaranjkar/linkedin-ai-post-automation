from aws_llm import ask_aws_llm

def generate_post(topic):

    prompt = f"""
    Write a LinkedIn post about:

    {topic}

    Requirements:
    - Professional tone
    - Short sentences
    - 120–180 words
    - Include bullet points
    - End with a question
    - Add 4 hashtags
    """

    response = ask_aws_llm(
        prompt=prompt,
        model_id="amazon.nova-lite-v1:0",
        max_tokens=500,
        temperature=0.7
    )

    return response["text"]