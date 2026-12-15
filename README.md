Linux System & Application Health Monitor

About the Project

This is a Python-based project I developed to practise Linux system monitoring and application health checks.

The project has two scripts. One monitors basic system resources, while the other checks whether a website or application is accessible. I also added logging to keep track of monitoring results and errors.

Features

1. System Health Monitor

The system health monitor collects information about:

CPU usage

Memory usage and available RAM

Disk usage and free space

Number of running processes

It checks whether CPU, memory or disk usage exceeds 80%. If the usage crosses this limit, it displays an alert. It also provides an overall system health status based on the detected alerts.

The monitoring results are saved in logs/system_health.log.

2. Application Health Checker

The application health checker checks whether a website or application is responding.

It:

Sends an HTTP request to the configured URL.

Checks the HTTP response status code.

Measures the response time.

Handles connection errors and request timeouts.

Displays whether the application is UP or DOWN.

The results are saved in logs/application_health.log.

Technologies Used

Ubuntu Linux (WSL2)

Python 3

psutil

urllib

Git and GitHub

Project Setup

1. Navigate to the project directory

cd linux-system-application-health-monitor

2. Create a virtual environment

python3 -m venv venv

3. Activate the virtual environment

source venv/bin/activate

4. Install the required dependency

pip install -r requirements.txt



Running the Scripts

To check system health:

python system_health_monitor.py

To check application availability:

python application_health_checker.py

The results will be displayed in the terminal and saved in the logs/ directory.

Project Structure

linux-system-application-health-monitor/
│
├── system_health_monitor.py
├── application_health_checker.py
├── requirements.txt
├── README.md
├── .gitignore
└── logs/
    ├── system_health.log
    └── application_health.log

What I Learned

1.While working on this project, I got hands-on experience with:

2.Using Python to collect Linux system information.

3.Monitoring CPU, memory and disk utilization.

4.Checking application availability using HTTP requests.

5.Handling connection errors and timeouts.

6.Working with Python logging.

7.Using virtual environments and managing dependencies in Linux.

Project Output

System Health Monitor

![System Health Monitor](screenshots/system-health-monitor.png)

Application Health Checker

![Application Health Checker](screenshots/application-health-checker.png)

Author

Pooja
