import requests

API_KEY = "ece1dd21a69e465c865063133396980c"
URL = "https://api.aviationstack.com/v1/flights"

params = {
    'access_key': API_KEY,
    'limit': 5  # pour un test rapide
}

response = requests.get(URL, params=params)
if response.status_code == 200:
    data = response.json()
    print("Voici quelques vols :")
    for flight in data.get('data', []):
        print(f"{flight.get('airline', {}).get('name', 'Unknown')} / {flight.get('flight', {}).get('iata', '-')}")
else:
    print("Erreur lors de la requête (code {})".format(response.status_code))
