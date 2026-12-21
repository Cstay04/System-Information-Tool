import psutil

def get_network_interfaces():

    interfaces = psutil.net_if_addrs()
    network_info = {}

    for interface, addresses in interfaces.items():

        address_info = []

        for address in addresses:
            address_info.append({
                "address": address.address,
                "netmask": address.netmask,
                "broadcast": address.broadcast,
                "family": str(address.family)
            })
        network_info[interface] = address_info

    return network_info

def get_network_stats():
    stats = psutil.net_if_stats()

    network_stats = {}

    for interface, stat in stats.items():

        network_stats[interface] = {
            "is_up" : stat.isup,
            "duplex": stat.duplex.name,
            "speed_mbps": stat.speed,
            "mtu" : stat.mtu
        }

    return network_stats

def get_network_io():
    io = psutil.net_io_counters(pernic=True)

    network_io = {}

    for interface, counters in io.items():

        network_io[interface] = {
            "bytes_sent" : counters.bytes_sent,
            "bytes_recv" : counters.bytes_recv,
            "packets_sent": counters.packets_sent,
            "packets_recv": counters.packets_recv,
            "errin": counters.errin,
            "errout": counters.errout,
            "dropin" : counters.dropin,
            "dropout": counters.dropout
        }

    return network_io

def get_all_network_info():

    network = {
        "interfaces" : get_network_interfaces(),
        "statistics" : get_network_stats(),
        "io" : get_network_io() 
    }

    return network