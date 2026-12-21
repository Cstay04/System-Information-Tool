import json

def display_json(display_data):
    return print(json.dumps(display_data,indent=4))

# def display_json(**kwargs):
#     return print(json.dumps(kwargs,indent=4))

def save_json(display_data, file_path):
    with open(file_path, 'w') as f:
        json.dump(display_data, f, indent=4)