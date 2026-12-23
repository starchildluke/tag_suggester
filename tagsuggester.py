import json
import random
import streamlit as st

# Determines input types
st.title('The Tag Suggester!')
st.write('This script extracts the tags from my blogs and generates randomised Google search URLs for content ideation.')

keyword = st.text_input('Enter additional keyword for search')
num_of_tags = st.number_input('Enter number of tags to load', 1, 2)
load_tag_ideas = st.button('Load tag ideas')

file_paths = [
    "sampleface.co.uk.json",
    "cultrface.co.uk.json",
    "logicface.co.uk.json",
    "playrface.co.uk.json"
]

def load_da_taxonomies():
    da_file_paths = [
        "distantarcade.co.uk.json",
        "distantarcade.co.uk_games.json",
        "distantarcade.co.uk_genres.json"
    ]

    with open(f"{da_file_paths[0]}", 'r') as a, \
         open(f"{da_file_paths[1]}", 'r') as b, \
         open(f"{da_file_paths[2]}", 'r') as c:
             tags = json.load(a)
             games = json.load(b)
             genres = json.load(c)

    return tags, games, genres

def randomise_tags(file_path, num_combinations=5):

    if isinstance(file_path, str):
        with open(file_path, 'r') as f:
            tag_data = json.load(f)
    elif isinstance(file_path, tuple):
        tags, games, genres = file_path
        tag_data = {
            "Name": tags["Name"] + games["Name"] + genres["Name"],
            "ID": tags["ID"] + games["ID"] + genres["ID"],
            "Count": tags["Count"] + games["Count"] + genres["Count"]
        }

    # Create a weighted distribution of tags
    tag_weights = [1/n for n in tag_data["Count"]]

    # Generate random combinations
    combinations = []
    for _ in range(num_combinations):
        combination = random.choices(tag_data["Name"], weights=tag_weights, k=num_of_tags)
        combinations.append(combination)

    return combinations

if load_tag_ideas:
    for file_path in file_paths:
        st.header(f"Ideas for {file_path.replace('.json', '')}")
        combinations = randomise_tags(file_path)
        for combination in combinations:
            if keyword:
                st.write(f"https://google.com/search?q={keyword.replace(' ','+')}+{'+'.join(combination).lower().replace(' ', '+')}")
            else:
                st.write(f"https://google.com/search?q={'+'.join(combination).lower().replace(' ', '+')}")

    st.header("Ideas for Distant Arcade")
    da_combinations = randomise_tags(load_da_taxonomies())
    for da_combination in da_combinations:
        if keyword:
            st.write(f"https://google.com/search?q={keyword.replace(' ','+')}+{'+'.join(da_combination).lower().replace(' ', '+')}")
        else:
            st.write(f"https://google.com/search?q={'+'.join(da_combination).lower().replace(' ', '+')}")