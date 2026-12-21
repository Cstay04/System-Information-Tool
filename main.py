from collectors.system import get_system_info
from utils.display_utils import print_json, write_json
from collectors.cpu import get_all_cpu_info
from collectors.memory import get_all_memory_info
from collectors.disk import get_all_disk_info
from collectors.network import get_all_network_info
from datetime import datetime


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

def main():
    device_info = collect_device_info()
    print_json(device_info)
    write_json(device_info, "device_info.json")
    


if __name__ == "__main__":
    main()