
import requests
from django.shortcuts import render


def pokemon_list(request):
    url = "https://pokeapi.co/api/v2/pokemon?limit=20"

    response = requests.get(url)
    data = response.json()

    pokemon = data["results"]

    name = request.GET.get("name")
    pokemon_info = None

    if name:
        pokemon_url = f"https://pokeapi.co/api/v2/pokemon/{name.lower()}/"

        pokemon_response = requests.get(pokemon_url)

        if pokemon_response.status_code == 200:
            pokemon_info = pokemon_response.json()

    context = {
        "pokemon": pokemon,
        "pokemon_info": pokemon_info,
        "search_name": name,
    }

    return render(request, "pokemon/index.html", context)

