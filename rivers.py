rivers = {
    "egypt": "nile",
    "india": "ganga",
    "china": "yangtze",
}

for country, river in rivers.items():
    print(f"The {river} runs through {country}.")

for river in rivers.values():
    print("\n",river.title())

for country in rivers.keys():
    print("\n",country.title())
    

