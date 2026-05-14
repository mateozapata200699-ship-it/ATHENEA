import json
import os

class Settings:
    def __init__(self, path="config.json"):
        self.path = path
        self.config = self.load_config()

    def load_config(self):
        try:
            full_path = os.path.join(os.getcwd(), self.path)

            with open(full_path, "r") as f:
                return json.load(f)

        except Exception as e:
            print("[ATHENEA ERROR CONFIG]", e)
            return {}
