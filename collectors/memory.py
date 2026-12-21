import psutil

def get_memory_info():

    memory = psutil.virtual_memory()

    memory_info = {
        "total": memory.total,
        "available": memory.available,
        "used": memory.used,
        "free": memory.free,
        "percent": memory.percent
    }

    return memory_info


def get_swap_info():

    swap = psutil.swap_memory()

    swap_info = {
        "total": (swap.total),
        "used" : (swap.used),
        "free": (swap.free),
        "percent": swap.percent
    }

    return swap_info

def get_all_memory_info():

    memory = {
        "physical" : get_memory_info(),
        "swap": get_swap_info()
    }

    return memory