import psutil
def check_ram(threshold):
    memory = psutil.virtual_memory()
    ram_usage = memory.percent
    if ram_usage > threshold:
        return ram_usage,True
    else:
        return ram_usage,False
