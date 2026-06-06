import json
import os


class DataManager:

    def __init__(self, main_file, pending_file):
        self.main_file = main_file
        self.pending_file = pending_file
        self.buffer = []

    def add_data(self, item):
        self.buffer.append(item)

    def save_pending(self):

        try:
            with open(self.pending_file, "w") as f:
                json.dump(self.buffer, f, indent=4)

            print("✓ Pending data saved")

        except Exception as e:
            print("Error saving pending data:", e)

    def save_final(self):

        try:

            existing = []

            if os.path.exists(self.main_file):

                try:
                    with open(self.main_file, "r") as f:
                        content = f.read().strip()

                        if content:
                            existing = json.loads(content)

                except Exception:
                    existing = []

            existing.extend(self.buffer)

            with open(self.main_file, "w") as f:
                json.dump(existing, f, indent=4)

            self.buffer.clear()

            if os.path.exists(self.pending_file):
                os.remove(self.pending_file)

            print("✓ Final data saved")

        except Exception as e:
            print("Error during final save:", e)

    def recover_pending(self):

        if not os.path.exists(self.pending_file):
            return

        try:

            with open(self.pending_file, "r") as f:

                content = f.read().strip()

                if not content:
                    print("Pending file empty.")
                    return

                recovered = json.loads(content)

            self.buffer.extend(recovered)

            print(f"✓ Recovered {len(recovered)} records")

        except json.JSONDecodeError:
            print("Corrupted pending file detected.")
            print("Starting with fresh buffer.")

        except Exception as e:
            print("Recovery error:", e)