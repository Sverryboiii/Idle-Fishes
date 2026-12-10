from pathlib import Path
import sys, os

class FileManager:
    def __init__(self):

        self.src_path = Path(sys._MEIPASS)\
            if hasattr(sys, "_MEIPASS") else Path(__file__).resolve().parent

    def get_path(self, relative_path):
        return os.path.join(self.src_path, relative_path)