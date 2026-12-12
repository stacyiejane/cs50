import json
import urllib.request

url = "https://itunes.apple.com/search?entity=song&limit=5&term=mavo"
with urllib.request.urlopen(url) as response:
    data = json.loads(response.read().decode())

for song in data["results"]:
    print(song["trackName"])