#Assignment 5b
#Author: Fang Zhao
#GitHub username: zhaof
#Description: Write a function that adds "Kardashian" to names starting with "K"

# Step 1: def add_surname
def add_surname(name_list):
    """Return a list of names that start with 'K', each with 'Kardashian' added."""

    # Step 2: create an empty list
    new_list = []
    # Step 3: loop through each name
    for name in name_list:
        if name.startswith('K'):
            new_name = name + " Kardashian"
            new_list.append(new_name)
    # Step 4: return the final list
    return new_list

#Step 4: test
#names = ["Kiki", "Krystal", "Pavel", "MaryKay", "Annie", "Koala"]
#result = add_surname(names)
#print(result)