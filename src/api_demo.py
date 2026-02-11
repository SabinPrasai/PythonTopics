import requests
url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)
data = response.json()

print(data[:2])

parsed = []
for post in data:
    parsed.append({
        "post_id": post["id"],
        "user_id": post["userID"],
        "title": post["title"]
    })

print(parsed[:2])