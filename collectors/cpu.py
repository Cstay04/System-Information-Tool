import psutil, cpuinfo
from utils.time_utils import format_seconds


def get_cpu_info():

    cpu_details = cpuinfo.get_cpu_info()

    cpu_info = {
        "name": cpu_details.get("brand_raw"),
        "vendor": cpu_details.get("vendor_id_raw"),
        "architecture": cpu_details.get("arch"),
        "bits": cpu_details.get("bits"),


        "cores":{
            "physical_cores": psutil.cpu_count(logical=False),
            "logical_cores": psutil.cpu_count(logical=True)
        }
        
    }
    return cpu_info


def get_cpu_frequency():

    frequency = psutil.cpu_freq()

    cpu_frequency = {
        "current_mhz": frequency.current if frequency else None,
        "min_mhz": frequency.min if frequency and frequency.min > 0 else None,
        "max_mhz": frequency.max if frequency else None,
    }

    return cpu_frequency


def get_cpu_usage(interval_seconds=1):

    usage = psutil.cpu_percent(interval=interval_seconds, percpu=True)

    cpu_usage = {
        "overall_percent": round(sum(usage)/ len(usage), 2) if usage else None,
        "per_core_percent": usage
    }

    return cpu_usage

def get_cpu_stats():

    stats = psutil.cpu_stats()

    cpu_stats = {
        "context_switches": stats.ctx_switches,
        "interrupts" : stats.interrupts,
        "soft_interrupts" : getattr(stats, "soft_interrupts", None),
        "syscalls" : getattr(stats, "syscall", None)
    }

    return cpu_stats

def get_cpu_times():

    times = psutil.cpu_times()

    cpu_times = {
        "user" : format_seconds(times.user),
        "system" : format_seconds(times.system),
        "idle" : format_seconds(times.idle)
    }

    return cpu_times


def get_cpu_load():
    try:
        load_1, load_5, load_15 = psutil.getloadavg()

        cpu_load ={
            "1_min": load_1,
            "5_min": load_5,
            "15_min": load_15
        }
    except (AttributeError, OSError):
        return None

    return cpu_load

def get_all_cpu_info():

    cpu = {
        "processor": get_cpu_info(),
        "frequency" : get_cpu_frequency(),
        "usage" : get_cpu_usage(),
        "statistics" : get_cpu_stats(),
        "times": get_cpu_times(),
        "load": get_cpu_load()
    }

    return cpu