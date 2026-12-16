from datetime import datetime

import requests


def generate_log(data):
    if not isinstance(data, list):
        raise ValueError("Log data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_data(url="https://jsonplaceholder.typicode.com/posts/1"):
    response = requests.get(url, timeout=10)
    if response.status_code == 200:
        return response.json()
    return {}


def main():
    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported",
    ]

    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))
    log_data.append(f"Post title: {post.get('title', 'No title found')}")
    generate_log(log_data)


if __name__ == "__main__":
    main()
