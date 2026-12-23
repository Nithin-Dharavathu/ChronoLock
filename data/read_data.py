import json

def Read_Data():
    with open("data/data_temp.json") as f:
        return json.load(f)