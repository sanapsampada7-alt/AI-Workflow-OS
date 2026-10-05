from pathlib import Path
import ast

from app.schemas.project_validation import (
    ValidationResponse,
    ValidationIssue,
)


class ProjectValidator:
    """
    Validates generated projects.
    """

    PROJECT_ROOT = Path("generated_projects")

    def validate(
        self,
        project_name: str,
    ) -> ValidationResponse:

        safe_name = (
            project_name.lower()
            .replace(" ", "_")
            .replace("-", "_")
        )

        project = self.PROJECT_ROOT / safe_name

        issues = []
        total_files = 0

        # ---------------------------------------------------------
        # Check whether generated project exists
        # ---------------------------------------------------------

        if not project.exists():

            issues.append(
                ValidationIssue(
                    file_path=str(project),
                    issue="Generated project does not exist",
                    severity="Error",
                )
            )

            return ValidationResponse(
                project_name=project_name,
                valid=False,
                total_files=0,
                issues=issues,
            )

        # ---------------------------------------------------------
        # Scan generated project
        # ---------------------------------------------------------

        for file in project.rglob("*"):

            if not file.is_file():
                continue

            # Ignore Python cache directories
            if "__pycache__" in file.parts:
                continue

            total_files += 1

            # Only validate Python files
            if file.suffix != ".py":
                continue

            relative_path = str(
                file.relative_to(project)
            )

            # -----------------------------------------------------
            # Empty __init__.py files are completely valid.
            # They are used to mark Python packages.
            # -----------------------------------------------------

            if file.name == "__init__.py":
                continue

            # -----------------------------------------------------
            # Other empty Python files are warnings
            # -----------------------------------------------------

            if file.stat().st_size == 0:

                issues.append(
                    ValidationIssue(
                        file_path=relative_path,
                        issue="Empty Python file",
                        severity="Warning",
                    )
                )

                continue

            # -----------------------------------------------------
            # Validate Python syntax
            # -----------------------------------------------------

            try:

                source = file.read_text(
                    encoding="utf-8"
                )

                ast.parse(source)

            except SyntaxError as e:

                issues.append(
                    ValidationIssue(
                        file_path=relative_path,
                        issue=f"Syntax Error: {e.msg}",
                        severity="Error",
                    )
                )

            except UnicodeDecodeError:

                issues.append(
                    ValidationIssue(
                        file_path=relative_path,
                        issue="Unable to decode Python file as UTF-8",
                        severity="Error",
                    )
                )

        # ---------------------------------------------------------
        # Determine project validity
        #
        # Warnings do NOT make the project invalid.
        # Only actual Errors make the project invalid.
        # ---------------------------------------------------------

        has_errors = any(
            issue.severity == "Error"
            for issue in issues
        )

        return ValidationResponse(
            project_name=project_name,
            valid=not has_errors,
            total_files=total_files,
            issues=issues,
        )