import requests
import random

def lookup(x):
    my_url = "https://pokeapi.co/api/v2/pokemon/" + str(x).lower()
    result = requests.get(my_url)


    info = result.json()

    name = info["name"].capitalize()
    id = info["id"]
    type = [t["type"]["name"] for t in info["types"]]
    stat = {s["stat"]["name"]: s["base_stat"] for s in info["stats"]}
    height = info["height"] /10
    weight = info["weight"]/ 10
    abil = [a["ability"]["name"] for a in info["abilities"]]

    print("")
    print("#" + str(id).zfill(3) + " " + name)
    print("type: " + ", ".join(type))
    print("height: " + str(height) + " m")
    print("weight: " + str(weight) + " kg")
    print("abilities: " + ", ".join(abil))
    print("stats:")
    for stat1, numstat in stat.items():
        print("  " + stat1 + ": " + str(numstat))

def main():
    print("Welcome to my pokedex")
    print("You can search by name or number")

    while True:
        user = input("\nenter a pokemon (or type random or quit): ").strip()

        if user.lower() == "quit":
            break
        elif user.lower() == "random":
            numrand = random.randint(1, 1010)
            print(f"picking number {numrand}...")
            lookup(numrand)
        else:
            lookup(user)

main()