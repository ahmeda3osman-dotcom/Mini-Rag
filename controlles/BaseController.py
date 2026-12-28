from helpers.config import get_settings, Settings
import os

class BaseController:
    def __init__(self):
        self.settings = get_settings()
        self.base_path = os.path.dirname(os.path.abspath(__file__))
        self.file_dir = os.path.join(self.base_path, "assets\\files")