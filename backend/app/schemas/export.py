from pydantic import BaseModel


class ExportResponse(BaseModel):
    """
    Response returned after exporting
    a generated project.
    """

    project_name: str
    zip_path: str
    status: str