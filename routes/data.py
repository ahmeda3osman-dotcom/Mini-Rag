from fastapi import APIRouter,FastAPI, Depends, UploadFile
import os
import aiofiles
from helpers.config import get_settings, Settings
from controlles import DataController
from controlles import ProjectController

basre_router = APIRouter()

@basre_router.post("/upload/{project_id}")
async def upload_file(project_id: str, file: UploadFile, app_settings = get_settings()):
    # validation
    is_valid = DataController().validate_upload_file(file=file)
    if not is_valid:
        return {"error": "Invalid file type or size."}

    project_dir_path = ProjectController().get_project_path(project_id=project_id)
    file_path = os.path.join(project_dir_path, file.filename)
    try:
        async with aiofiles.open(file_path, 'wb') as out_file:
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE):  # Read the file in chunks
                await out_file.write(chunk)
    except Exception as e:
        return {"error": f"Failed to upload file: {str(e)}"}


    return {"message": f"folder '{project_dir_path}' File '{file.filename}' uploaded successfully to project '{project_id}'."}
