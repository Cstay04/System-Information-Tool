import platform, socket, psutil, time, getpass, ctypes
from utils.time_utils import format_seconds
from ctypes import wintypes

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
        "uptime": uptime,
        "domain": get_domain_info()
    }

    return system_info


def get_domain_info():

    if platform.system() != "Windows":
        return None

    netapi32 = ctypes.WinDLL("Netapi32")

    name_buffer = ctypes.c_void_p()
    join_status = wintypes.DWORD()

    result = netapi32.NetGetJoinInformation(
        None,
        ctypes.byref(name_buffer),
        ctypes.byref(join_status)
    )

    if result != 0:
        return None

    try:
        join_name = ctypes.wstring_at(name_buffer.value)
    finally:
        netapi32.NetApiBufferFree(name_buffer)

    status = {
        0: "UNKNOWN",
        1: "UNJOINED",
        2:"WORKGROUP",
        3:"DOMAIN"
    }

    join_type = status.get(join_status.value, "UNKNOWN")

    domain = {
        "is_domain_joined" : join_type == "DOMAIN",
        "join_type" : join_type,
        "domain_name": join_name if join_type == "DOMAIN" else None,
        "workgroup_name" : join_name if join_type == "WORKGROUP" else None
    }

    return domain
