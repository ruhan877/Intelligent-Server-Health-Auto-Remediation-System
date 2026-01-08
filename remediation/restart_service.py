import subprocess
import time
def restart_service(service_name,retries=3,wait_seconds=3):
    for attempt in range(1,retries+1):
        subprocess.run(
            ["systemctl","restart",service_name],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        time.sleep(wait_seconds)
        status = subprocess.run(
            ["systemctl","is-active",service_name],
            stdout=subprocess.PIPE,
            text=True
        )
        if status.stdout.strip() == "active":
            return True
    return False