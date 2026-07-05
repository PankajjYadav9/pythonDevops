import requests

joke_url = "https://official-joke-api.appspot.com/random_joke"

def get_joke():
    joke = requests.get(url=joke_url)
    final_joke = joke.json()["setup"] + joke.json()["punchline"]
    return final_joke
final_joke = get_joke()
print(final_joke)

# function values return bhi kar sakte hai 
# agar aap fucntion k ander se return kara rahe ho  print nahi kararahe ho just return kara rahe ho so then 
#jaha function call hai waha catch karana hoga 