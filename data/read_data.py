import json

def read_data():
    with open("data/data_temp.json") as f:
        return json.load(f)