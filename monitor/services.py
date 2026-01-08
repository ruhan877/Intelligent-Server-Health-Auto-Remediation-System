import subprocess
def is_service_running(service_name):
    try:
        result= subprocess.run(
            ["systemctl","is-active",service_name],
            stdout = subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True

        )
        return result.stdout.strip() == "active"
    except Exception:
        return False