
import psutil
import logging

# Configure logging
logging.basicConfig(
    filename="logs/system_health.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Store detected alerts
alerts = []


def check_cpu():
    cpu_usage = psutil.cpu_percent(interval=1)

    print("\n----- CPU HEALTH -----")
    print(f"CPU Usage: {cpu_usage}%")

    logging.info(f"CPU Usage: {cpu_usage}%")

    if cpu_usage > 80:
        print("ALERT: High CPU usage!")
        logging.warning("High CPU usage detected!")
        alerts.append("High CPU usage")
    else:
        print("CPU Status: Normal")
        logging.info("CPU Status: Normal")


def check_memory():
    memory = psutil.virtual_memory()

    print("\n----- MEMORY HEALTH -----")
    print(f"Memory Usage: {memory.percent}%")
    print(f"Available Memory: {memory.available / (1024 ** 3):.2f} GB")

    logging.info(f"Memory Usage: {memory.percent}%")

    if memory.percent > 80:
        print("ALERT: High memory usage!")
        logging.warning("High memory usage detected!")
        alerts.append("High memory usage")
    else:
        print("Memory Status: Normal")
        logging.info("Memory Status: Normal")


def check_disk():
    disk = psutil.disk_usage('/')

    print("\n----- DISK HEALTH -----")
    print(f"Disk Usage: {disk.percent}%")
    print(f"Free Disk Space: {disk.free / (1024 ** 3):.2f} GB")

    logging.info(f"Disk Usage: {disk.percent}%")

    if disk.percent > 80:
        print("ALERT: High disk usage!")
        logging.warning("High disk usage detected!")
        alerts.append("High disk usage")
    else:
        print("Disk Status: Normal")
        logging.info("Disk Status: Normal")


def check_processes():
    process_count = len(psutil.pids())

    print("\n----- PROCESS HEALTH -----")
    print(f"Running Processes: {process_count}")

    logging.info(f"Running Processes: {process_count}")


def overall_health():
    print("\n----- OVERALL SYSTEM HEALTH -----")

    if alerts:
        print("System Status: WARNING")
        print("Issues detected:")

        for alert in alerts:
            print(f"- {alert}")

        logging.warning(f"Overall System Health: WARNING - {alerts}")
    else:
        print("System Status: HEALTHY")
        logging.info("Overall System Health: HEALTHY")


def main():
    print("================================")
    print("     SYSTEM HEALTH MONITOR")
    print("================================")

    check_cpu()
    check_memory()
    check_disk()
    check_processes()
    overall_health()


if __name__ == "__main__":
    main()
