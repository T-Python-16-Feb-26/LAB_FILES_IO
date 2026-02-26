import json

FILE_NAME = "library_data.json"

def load_library():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return {}

def save_library(library):
    with open(FILE_NAME, "w") as file:
        json.dump(library, file, indent=4)

