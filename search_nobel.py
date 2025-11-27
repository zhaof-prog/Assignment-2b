# Assignment 10b
# Author: Fang Zhao
# GitHub username: zhaof
# Description: Search Nobel Prize winners by year and category.

import json

def search_nobel(year, category):
    # Load the JSON file
    with open('nobels.json', 'r') as infile:
        data = json.load(infile)

    surnames = []

    # Iterate over all prize entries
    for prize in data["prizes"]:
        if prize.get("year") == year and prize.get("category") == category:
            # Some categories may have no laureates
            if "laureates" in prize:
                for person in prize["laureates"]:
                    # We assume surname exists because assignment guarantees it
                    surnames.append(person["surname"])

    # Sort alphabetically
    surnames.sort()

    return surnames

