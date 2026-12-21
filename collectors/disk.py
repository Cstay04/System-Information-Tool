import psutil

def get_disk_partitions():

    partitions = psutil.disk_partitions()
    disk_info = []
    
    for partition in partitions:
        disk_info.append({
            "device": partition.device,
            "mountpoint": partition.mountpoint,
            "filesystem":partition.fstype
        })

    return disk_info


def get_disk_usage():

    disk_usage = {}
    for partition in get_disk_partitions():
        try:
            usage = psutil.disk_usage(partition["mountpoint"])

            disk_usage [partition["mountpoint"]] = {
                "total" : usage.total,
                "used" : usage.used,
                "free" : usage.free,
                "percent": usage.percent
            }

        except PermissionError:
            continue

    return disk_usage

def get_disk_io():

    io = psutil.disk_io_counters()

    if io == None:
        return None

    disk_io = {
        "read_count" : io.read_count,
        "write_count": io.write_count,
        "read_bytes" : io.read_bytes,
        "write_bytes": io.write_bytes,
        "read_time": io.read_time,
        "write_time" : io.write_time
    }

    return disk_io


def get_all_disk_info():

    disk = {
        "partitions" : get_disk_partitions(),
        "usage" : get_disk_usage(),
        "io" : get_disk_io()
    }

    return disk