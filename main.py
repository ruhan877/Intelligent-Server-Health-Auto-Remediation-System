from monitor.cpu import check_cpu
from monitor.memory import check_ram
from monitor.disk import check_disk
from monitor.services import is_service_running
from remediation.restart_service import restart_service
from logger import log_info,log_error
from alerts.email_alert import send_email_alert
from alerts.slack_alert import send_slack_alert
import yaml
import time

 
CPU_THRESHOLD=80
RAM_THRESHOLD=85
DISK_THRESHOLD=90
CHECK_INTERVAL=10

config = yaml.safe_load(open("config.yaml"))

SERVICES = ["ssh"]

while True:
    cpu,cpu_alert=check_cpu(CPU_THRESHOLD)
    ram,ram_alert=check_ram(RAM_THRESHOLD)
    disk,disk_alert=check_disk(DISK_THRESHOLD)
    print(f"CPU Usage: {cpu}%")
    print(f"RAM Usage: {ram}%")
    print(f"Disk Usage:{disk}")
    for service in SERVICES:
        if not is_service_running(service):
            log_error(f"{service} is DOWN. Attempting restart.")
            recovered=restart_service(service)
            if recovered:
                log_info(f"{service} restart successfully")
                print(f"{service} needs manual intervation")
            else:
                log_error(f"CRITICAL: {service} is DOWN and auto-remediation FAILED.")
                print(f"🚨 {service} needs manual intervention")
    time.sleep(CHECK_INTERVAL)

if cpu_alert:
    print("cpu threshold exceeded!")
else:
    print("cpu is normal")

if ram_alert:
    print("ram threshold exceeded! ")
else:
    print("Ram is normal")

if disk_alert:
    print("disk threshold exceeded! ")
else:
    print("disk is normal")