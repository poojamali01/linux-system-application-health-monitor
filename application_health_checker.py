
import urllib.request
import urllib.error
import time
import logging

# Application configuration
APP_URL = "https://www.google.com"
TIMEOUT = 10

# Configure logging
logging.basicConfig(
    filename="logs/application_health.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def check_application():
    print("\n================================")
    print("     APPLICATION HEALTH CHECKER")
    print("================================")

    print(f"Checking application: {APP_URL}")

    start_time = time.time()

    try:
        # Send HTTP request
        request = urllib.request.Request(
            APP_URL,
            headers={"User-Agent": "Python Application Health Monitor"}
        )

        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            status_code = response.status

        # Calculate response time
        response_time = (time.time() - start_time) * 1000

        if 200 <= status_code < 300:
            status = "UP"
            print(f"HTTP Status Code: {status_code}")
            print(f"Response Time: {response_time:.2f} ms")
            print(f"Application Status: {status}")

            logging.info(
                f"Application: {APP_URL} | "
                f"HTTP Status: {status_code} | "
                f"Response Time: {response_time:.2f} ms | "
                f"Status: {status}"
            )

        else:
            status = "DOWN"
            print(f"HTTP Status Code: {status_code}")
            print(f"Application Status: {status}")

            logging.warning(
                f"Application: {APP_URL} | "
                f"HTTP Status: {status_code} | "
                f"Status: {status}"
            )

    except urllib.error.HTTPError as error:
        response_time = (time.time() - start_time) * 1000

        print(f"HTTP Status Code: {error.code}")
        print(f"Application Status: DOWN")
        print(f"Error: {error.reason}")

        logging.error(
            f"Application: {APP_URL} | "
            f"HTTP Error: {error.code} | "
            f"Response Time: {response_time:.2f} ms"
        )

    except (urllib.error.URLError, TimeoutError, OSError) as error:
        response_time = (time.time() - start_time) * 1000

        print("Application Status: DOWN")
        print(f"Error: {error}")

        logging.error(
            f"Application: {APP_URL} | "
            f"Connection Error: {error} | "
            f"Response Time: {response_time:.2f} ms"
        )


if __name__ == "__main__":
    check_application()
