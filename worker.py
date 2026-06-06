import time
from datetime import datetime


class Worker:

    def __init__(self, data_manager):
        self.data_manager = data_manager
        self.counter = 0

    def process(self):

        self.counter += 1

        record = {
            "id": self.counter,
            "timestamp": str(datetime.now()),
            "prediction": f"AI_Result_{self.counter}"
        }

        self.data_manager.add_data(record)

        print("Processed:", record)

        time.sleep(2)