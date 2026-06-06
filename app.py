import os
import logging

from config import DATA_FILE
from config import PENDING_FILE
from config import LOG_FILE

from data_manager import DataManager
from worker import Worker
from shutdown_manager import ShutdownManager


def setup():

    os.makedirs("data", exist_ok=True)
    os.makedirs("logs", exist_ok=True)

    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            f.write("[]")

    if not os.path.exists(PENDING_FILE):
        with open(PENDING_FILE, "w") as f:
            f.write("[]")

    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s - %(message)s"
    )


def main():

    setup()

    dm = DataManager(
        DATA_FILE,
        PENDING_FILE
    )

    dm.recover_pending()

    shutdown_manager = ShutdownManager(dm)

    worker = Worker(dm)

    print("\n")
    print("=" * 50)
    print("Graceful Shutdown & Cleanup System")
    print("=" * 50)
    print("Press CTRL + C to stop safely")
    print("=" * 50)

    while shutdown_manager.running:

        worker.process()


if __name__ == "__main__":
    main()