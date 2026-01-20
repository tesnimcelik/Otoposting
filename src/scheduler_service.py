# src/scheduler_service.py

import schedule
import time


def start_scheduler():
    schedule.every(10).seconds.do(
        lambda: print("⏰ Zamanlayıcı kontrol ediyor...")
    )

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    start_scheduler()
