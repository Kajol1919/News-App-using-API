# pip install requests
import requests     
API_KEY = "API key from newsdata.io"   # use your own API key from newsdata.io
URL = f"https://newsdata.io/api/1/latest?apikey={API_KEY}&country=in,au,ca,us,gb&language=en&category=technology"


response = requests.get(URL)
results = response.json()['results']

# JSON Formatter add in chrome extension to view the JSON data in a formatted way

for index, result in enumerate(results):
    print(f"Article {index + 1}:")
    print(result['title']) , print(result['link'])
    print("\n*******************\n")