import platform, socket, psutil, time, getpass
from utils.time_utils import format_seconds

def get_system_info():

    uptime_sec = time.time() - psutil.boot_time()
    uptime = format_seconds(uptime_sec)

    system_info={
        "hostname": socket.gethostname(),
        "username": getpass.getuser(),
        
        "os":{
            "name": platform.system(),
            "version": platform.release(),
            "build": platform.version(),
        },

        "architecture":platform.machine(),
        "uptime": uptime
    }

    return system_info