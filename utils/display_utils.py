import json

def print_json(display_data):
    return print(json.dumps(display_data,indent=4))

def write_json(display_data, file_path):
    with open(file_path, 'w') as f:
        json.dump(display_data, f, indent=4)

def collect_device_info():

    device_info = {
        "timestamp": datetime.now().astimezone().isoformat(),
        "system": get_system_info(),
        "cpu": get_all_cpu_info(),
        "memory": get_all_memory_info(),
        "disk": get_all_disk_info(),
        "network": get_all_network_info()
    }

    return device_info