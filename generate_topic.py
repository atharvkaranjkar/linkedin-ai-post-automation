import os
from aws_llm import ask_aws_llm

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv():
        return False

load_dotenv()

def generate_topic():

    prompt = """
    Generate ONE LinkedIn topic about AI or Data Analytics.
    Avoid generic topics.
    Return only the topic title.
    """

    response = ask_aws_llm(
        prompt=prompt,
        model_id="amazon.nova-lite-v1:0",
        max_tokens=100,
        temperature=0.7
    )

    return response["text"].strip()
