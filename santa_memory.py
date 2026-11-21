from pathlib import Path
import json

class Santa_memory:
    def __init__(self):
        self.projects = []
        print("Santa_memory init")
        file = Path("./data.txt")
        if file.is_file():
            with open("./data.txt", mode="r", encoding="utf-8") as f:
                text = f.read()
                self.projects = json.loads(text)
                print("data file loaded")
    def save(self):
        with open("./data.txt", mode="w", encoding="utf-8") as f:
            text = json.dumps(self.projects)
            f.write(text)
    