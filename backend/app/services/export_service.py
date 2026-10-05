from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


class ExportService:
    """
    Creates a clean downloadable ZIP archive
    for a generated project.
    """

    EXPORT_ROOT = Path("exports")
    PROJECT_ROOT = Path("generated_projects")

    def __init__(self):
        self.EXPORT_ROOT.mkdir(
            parents=True,
            exist_ok=True,
        )

    def export_project(
        self,
        project_name: str,
    ) -> dict:
        """
        Export a generated project as a clean ZIP archive.

        Excludes:
        - __pycache__ directories
        - .pyc files
        - .pyo files
        """

        safe_name = (
            project_name.lower()
            .replace(" ", "_")
            .replace("-", "_")
        )

        source = self.PROJECT_ROOT / safe_name

        if not source.exists():
            raise FileNotFoundError(
                f"Generated project '{project_name}' not found."
            )

        zip_path = self.EXPORT_ROOT / f"{safe_name}.zip"

        # Remove previous export
        if zip_path.exists():
            zip_path.unlink()

        files_exported = 0

        with ZipFile(
            zip_path,
            "w",
            ZIP_DEFLATED,
        ) as archive:

            for file in source.rglob("*"):

                if not file.is_file():
                    continue

                # -------------------------------------------------
                # Exclude Python cache directories
                # -------------------------------------------------

                if "__pycache__" in file.parts:
                    continue

                # -------------------------------------------------
                # Exclude compiled Python files
                # -------------------------------------------------

                if file.suffix in {
                    ".pyc",
                    ".pyo",
                }:
                    continue

                # -------------------------------------------------
                # Add file to ZIP
                # -------------------------------------------------

                archive.write(
                    file,
                    arcname=file.relative_to(source),
                )

                files_exported += 1

        return {
            "project_name": project_name,
            "zip_path": str(zip_path),
            "files_exported": files_exported,
            "status": "success",
        }