import signal
import sys
import logging


class ShutdownManager:

    def __init__(self, data_manager):

        self.data_manager = data_manager
        self.running = True

        signal.signal(signal.SIGINT, self.shutdown)

        try:
            signal.signal(signal.SIGTERM, self.shutdown)
        except AttributeError:
            pass

    def shutdown(self, signum, frame):

        logging.info("Shutdown initiated")

        print("\n")
        print("=" * 40)
        print("Graceful Shutdown Started")
        print("=" * 40)

        try:

            self.data_manager.save_pending()

            self.data_manager.save_final()

        except Exception as e:
            print("Cleanup error:", e)

        print("✓ Cleanup Completed")
        print("✓ System Stopped Safely")

        self.running = False

        sys.exit(0)