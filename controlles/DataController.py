from .BaseController import BaseController
from  fastapi import UploadFile

class DataController(BaseController):
    def __init__(self):
        super().__init__()

    def validate_upload_file(self, file: UploadFile):
        if file.content_type not in self.settings.FILE_ALLOWED_EXTENSIONS:
            raise ValueError(f"Invalid file type. Allowed types: {self.settings.FILE_ALLOWED_EXTENSIONS}")

        if file.size > self.settings.FILE_MAX_SIZE_MB * 1024 * 1024:
            raise ValueError(f"File size exceeds the maximum limit of {self.settings.FILE_MAX_SIZE_MB} MB.")

        return True