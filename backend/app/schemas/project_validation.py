from typing import List

from pydantic import BaseModel


class ValidationIssue(BaseModel):
    """
    Represents one validation issue.
    """

    file_path: str
    issue: str
    severity: str


class ValidationResponse(BaseModel):
    """
    Validation report for a generated project.
    """

    project_name: str
    valid: bool
    total_files: int
    issues: List[ValidationIssue]