import requests

base_url = "https://pokeapi.co/api/v2"

def get_pokemon_info(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        print(f"Failed to retrieve data: {response.status_code}")
        return None

def get_pokemon_generation(name):
    url = f"{base_url}/pokemon-species/{name}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        return data["generation"]["name"].upper()
    else:
        print(f"Failed to retrieve pokemons data: {response.status_code}")
        return None
    
def get_pokemon_types(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        types = [t['type']['name'] for t in data['types']]
        if types:
            if len(types) == 1:
                type_1 = types[0]
                return type_1
            elif len(types) == 2:
                return ", ".join(types).upper()
            else:
                types = ("This Pokémon has no types or an unexpected format.")
                return types
    else:
        print(f"Failed to retrieve data: {response.status_code}")
        return None

def comparison():
    print("Do you want to get the Stats for a Pokemon, then type 1")
    print("Or do you want to compare 2 Pokemons, then type 2")
    inputusr = input("Input here: ")
    if int(inputusr) == 1.0:
        pokemon_name = input("On which Pokemon do you wish to get information? ").lower()
        pokemon_info = get_pokemon_info(pokemon_name)
        if pokemon_info:
            generation = get_pokemon_generation(pokemon_name)
            pokemon_type = get_pokemon_types(pokemon_name)
            print(f"Name:           {pokemon_info["name"].capitalize()}")
            print(f"ID:             {pokemon_info["id"]}")
            print(f"Weight:         {pokemon_info["weight"]}")
            print(f"Height:         {pokemon_info["height"]}")
            print(f"Type:           {pokemon_type}")
            if generation:
                print(f"Generation: {generation}")
            else:
                print("No data available for that Pokemon.")
    elif int(inputusr) == 2:
        pokemon_comp_1 = input("Whats the first Pokemon? ").lower()
        pokemon_comp_2 = input("And what is the second Pokemon? ").lower()
        pokemon_info = get_pokemon_info(pokemon_comp_1)
        if pokemon_info:
            name1 = pokemon_info["name"]
            weight1 = pokemon_info["weight"]
            height1 = pokemon_info["height"]
        pokemon_info = get_pokemon_info(pokemon_comp_2)
        if pokemon_info:
            name2 = pokemon_info["name"]
            weight2 = pokemon_info["weight"]
            height2 = pokemon_info["height"]

        print("")

        print(f"            {name1.capitalize()}             to             {name2.capitalize()}")
        print(f"Weight:     {weight1 / 10}kg                                     {weight2 / 10}kg")
        print(f"Height:     {height1 / 10}m                                      {height2 / 10}m")
        print("")

comparison()

