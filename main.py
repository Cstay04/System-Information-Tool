from collectors.system import get_system_info
import json

def main():
    system_info = get_system_info()
    print(json.dumps(system_info,indent=4))


if __name__ == "__main__":
    main()