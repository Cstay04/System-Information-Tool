from datetime import timedelta

def format_seconds(seconds):
    return str(timedelta(seconds=int(seconds)))