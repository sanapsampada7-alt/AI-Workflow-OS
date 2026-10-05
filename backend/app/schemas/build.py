from pydantic import BaseModel


class BuildResponse(BaseModel):
    """
    Response returned after writing the generated project to disk.
    """

    project_name: str
    project_path: str
    files_written: int
    status: str