import psutil
def check_cpu(threeshold):
    cpu_usage=psutil.cpu_percent(interval=1)
    if cpu_usage>threeshold:
        return cpu_usage,True
    else:
        return cpu_usage,False