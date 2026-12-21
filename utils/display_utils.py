import json

def display_json(display_data):
    return print(json.dumps(display_data,indent=4))

# def display_json(**kwargs):
#     return print(json.dumps(kwargs,indent=4))