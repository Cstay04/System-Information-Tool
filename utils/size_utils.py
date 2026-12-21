def format_bytes(size):

    if size is None:
        return None

    units = ["B", "KB","MB","GB","TB"]

    for unit in units:
        if size < 1024:
            return "%.2f %s" % (size,unit)

        size /= 1024

    return "%.2f PB" % size