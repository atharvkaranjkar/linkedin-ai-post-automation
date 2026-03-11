from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_topic():

    prompt = """
    Generate ONE LinkedIn topic about AI or Data Analytics.
    Avoid generic topics.
    Return only the topic title.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )

    return response.choices[0].message.content.strip()