from collectors.system import get_system_info
from collectors.cpu import *
from utils.display_utils import display_json


def main():
    display_json(get_system_info())
    display_json(get_all_cpu_info())


if __name__ == "__main__":
    main()