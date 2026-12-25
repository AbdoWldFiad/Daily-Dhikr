
from winotify import Notification
import time

# Configuration
APP_ID = "Daily Dhikr"
TITLE = "ذكر"
MESSAGE = "اللهم صل وسلم وبارك على سيدنا محمد"
INTERVAL_MINUTES = 5


def show_notification():
    toast = Notification(
        app_id=APP_ID,
        title=TITLE,
        msg=MESSAGE,
        duration="short"
    )
    toast.show()


def main():
    print("Daily Dhikr is running...")

    while True:
        try:
            show_notification()
        except Exception as error:
            print(f"Notification error: {error}")

        time.sleep(INTERVAL_MINUTES * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nDaily Dhikr stopped.")
