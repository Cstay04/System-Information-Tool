from collectors.system import get_system_info
from utils.display_utils import display_json,save_json
from collectors.cpu import *
from collectors.memory import *
from collectors.disk import * 
from collectors.network import *
from datetime import datetime



def main():
    device_info = {
        "timestamp" : datetime.now().astimezone().isoformat(),
        "system" : get_system_info(),
        "cpu" : get_all_cpu_info(),
        "memory" : get_all_memory_info(),
        "disk" : get_all_disk_info(),
        "network" : get_all_network_info()
    }

    display_json(device_info)
    save_json(device_info, "device_info.json")
    


if __name__ == "__main__":
    main()