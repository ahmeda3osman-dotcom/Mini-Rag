from .BaseController import BaseController
from  fastapi import UploadFile
import os

class ProjectController(BaseController):
    def __init__(self):
        super().__init__()

    def get_project_path(self, project_id: str):
        # Assuming projects are stored in a directory named "projects"
        base_path = self.file_dir  # Use the file_dir from BaseController
        project_path = os.path.join(base_path, project_id)

        if not os.path.exists(project_path):
            os.makedirs(project_path)  # Create the directory if it doesn't exist

        return project_path