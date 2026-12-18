import platform
import socket
import psutil
import time
import getpass
from datetime import timedelta

def get_system_info():

    uptime_sec = time.time() - psutil.boot_time()
    uptime = str(timedelta(seconds=int(uptime_sec)))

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