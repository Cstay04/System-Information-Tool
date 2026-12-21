from collectors.system import get_system_info
from utils.display_utils import display_json
from collectors.cpu import *
from collectors.memory import *



def main():
    device_info = {
        "system" : get_system_info(),
        "cpu" : get_all_cpu_info(),
        "memory" : get_all_memory_info()
    }

    display_json(device_info)


if __name__ == "__main__":
    main()