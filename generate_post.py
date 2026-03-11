from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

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

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )

    return response.choices[0].message.content