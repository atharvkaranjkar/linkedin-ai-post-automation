from generate_topic import generate_topic
from generate_post import generate_post
from topic_db import topic_exists, save_topic
from linkedin_api import post_to_linkedin


def run():

    topic = generate_topic()

    if topic_exists(topic):
        print("Topic already used")
        return

    post = generate_post(topic)

    print("Posting to LinkedIn...")

    post_to_linkedin(post)

    save_topic(topic)

    print("Posted successfully!")


if __name__ == "__main__":
    run()