import psutil
def check_disk(threshold,path="/"):
    disk = psutil.disk_usage(path)
    disk_usage=disk.percent

    if disk_usage > threshold:
        return disk_usage,True
    else:
        return disk_usage,False
    