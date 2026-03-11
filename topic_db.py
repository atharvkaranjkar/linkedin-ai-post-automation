import csv

FILE = "topics.csv"

def topic_exists(topic):

    try:
        with open(FILE, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if topic in row:
                    return True
    except:
        return False

    return False


def save_topic(topic):

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([topic])