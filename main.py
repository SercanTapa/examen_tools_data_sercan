import requests
import re
import yaml

joke_url = "https://icanhazdadjoke.com"
amount_of_jokes = 5

post_url = "https://httpbin.org/post"

headers = {
    "Accept": "application/json"
}
jokes = []

for i in range(amount_of_jokes):
    response = requests.get(joke_url, headers=headers)
    response.raise_for_status()
    data = response.json()

    joke = data["joke"]
    joke_id = data["id"]

    intro = re.search(r"^.{0,20}", joke, re.DOTALL).group()

    jokes.append({
        "intro": intro,
        "joke": joke,
        "id": joke_id
    })

output = {
        "jokes": jokes
    }

print(yaml.safe_dump(output, sort_keys=False, allow_unicode=True))

post_data = {
    "naam": "Sercan"
}

post_response = requests.post(post_url, data=post_data)
post_response.raise_for_status()


print(post_response.text)


post_result = post_response.json()


ip_address = post_result["origin"]


print(f"Mijn IP-adres is: {ip_address}")
