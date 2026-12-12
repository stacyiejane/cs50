import argparse


def format_log(topic: str, minutes: int) -> str:
    return f"Logged {minutes} min of {topic}!"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Log your daily study sprint")
    parser.add_argument("--topic", required=True)
    parser.add_argument("--minutes", type=int, required=True)
    args = parser.parse_args()

    print(format_log(args.topic, args.minutes))