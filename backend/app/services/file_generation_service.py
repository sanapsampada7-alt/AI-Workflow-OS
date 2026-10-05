from pathlib import Path
from shutil import copy2, rmtree
from typing import List


class FileGenerationService:
    """
    Builds a runnable FastAPI project from AI-generated artifacts.
    """

    OUTPUT_ROOT = Path("generated_projects")
    TEMPLATE_ROOT = Path("app/templates")

    def __init__(self):
        self.OUTPUT_ROOT.mkdir(
            parents=True,
            exist_ok=True,
        )

    def build_project(
        self,
        project_name: str,
        artifacts: List,
    ) -> dict:
        """
        Build an entire generated project.
        """

        safe_name = (
            project_name.lower()
            .replace(" ", "_")
            .replace("-", "_")
        )

        project_root = self.OUTPUT_ROOT / safe_name

        if project_root.exists():
            rmtree(project_root)

        project_root.mkdir(
            parents=True,
            exist_ok=True,
        )

        self._create_project_structure(project_root)

        self._copy_templates(project_root)

        files_written = self.write_multiple(
            project_root,
            artifacts,
        )

        # Integrate generated FastAPI routers into main.py.
        self._integrate_api_routes(project_root)

        return {
            "project_name": project_name,
            "project_path": str(project_root),
            "files_written": files_written,
            "status": "success",
        }

    def write_multiple(
        self,
        project_root: Path,
        artifacts: List,
    ) -> int:

        count = 0

        for artifact in artifacts:

            count += self.write_generated_file(
                project_root,
                artifact.file_path,
                artifact.code,
            )

        return count

    def write_generated_file(
        self,
        project_root: Path,
        relative_path: str,
        code: str,
    ) -> int:

        destination = project_root / relative_path

        destination.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        destination.write_text(
            code,
            encoding="utf-8",
        )

        return 1

    def _create_project_structure(
        self,
        project_root: Path,
    ):

        folders = [
            "app",
            "app/api",
            "app/api/routes",
            "app/models",
            "app/repositories",
            "app/services",
            "app/schemas",
            "app/database",
            "tests",
            "docs",
        ]

        for folder in folders:

            (
                project_root / folder
            ).mkdir(
                parents=True,
                exist_ok=True,
            )

    def _copy_templates(
        self,
        project_root: Path,
    ):
        """
        Copy starter files into the generated project.
        """

        template_map = {
            "main.py": "app/main.py",
            "database.py": "app/database.py",
            "config.py": "app/config.py",
            "env.example": ".env.example",
        }

        for source, destination in template_map.items():

            src = self.TEMPLATE_ROOT / source

            if src.exists():

                dst = project_root / destination

                dst.parent.mkdir(
                    parents=True,
                    exist_ok=True,
                )

                copy2(
                    src,
                    dst,
                )

        init_file = self.TEMPLATE_ROOT / "init.py"

        if init_file.exists():

            packages = [
                "app",
                "app/api",
                "app/api/routes",
                "app/models",
                "app/repositories",
                "app/services",
                "app/database",
                "app/schemas",
            ]

            for package in packages:

                copy2(
                    init_file,
                    project_root / package / "__init__.py",
                )

        self._generate_readme(project_root)

        self._generate_gitignore(project_root)

        self._generate_requirements(project_root)

    def _integrate_api_routes(
        self,
        project_root: Path,
    ):
        """
        Automatically discover generated FastAPI routers
        and include them in app/main.py.
        """

        main_file = project_root / "app" / "main.py"
        routes_dir = (
            project_root
            / "app"
            / "api"
            / "routes"
        )

        if not main_file.exists():
            return

        if not routes_dir.exists():
            return

        route_files = sorted(
            routes_dir.glob("*.py")
        )

        route_files = [
            file
            for file in route_files
            if file.name != "__init__.py"
        ]

        if not route_files:
            return

        original = main_file.read_text(
            encoding="utf-8"
        )

        imports = []
        includes = []

        for route_file in route_files:

            module_name = route_file.stem

            imports.append(
                f"from app.api.routes.{module_name} "
                f"import router as {module_name}_router"
            )

            includes.append(
                f"app.include_router({module_name}_router)"
            )

        import_block = "\n".join(imports)

        include_block = "\n".join(includes)

        generated_main = f'''from fastapi import FastAPI

{import_block}


app = FastAPI(
    title="Generated AI Project",
    version="1.0.0",
)


@app.get("/")
def root():
    return {{
        "message": "Generated by AI Workflow OS"
    }}


@app.get("/health")
def health():
    return {{
        "status": "healthy"
    }}


{include_block}
'''

        main_file.write_text(
            generated_main,
            encoding="utf-8",
        )

    def _generate_readme(
        self,
        project_root: Path,
    ):

        (
            project_root / "README.md"
        ).write_text(
            "# Generated by AI Workflow OS\n",
            encoding="utf-8",
        )

    def _generate_gitignore(
        self,
        project_root: Path,
    ):

        (
            project_root / ".gitignore"
        ).write_text(
            "__pycache__/\n"
            "*.pyc\n"
            ".venv/\n"
            ".env\n",
            encoding="utf-8",
        )

    def _generate_requirements(
        self,
        project_root: Path,
    ):

        (
            project_root / "requirements.txt"
        ).write_text(
            "\n".join(
                [
                    "fastapi",
                    "uvicorn",
                    "sqlalchemy",
                    "pydantic",
                    "python-dotenv",
                    "psycopg2-binary",
                ]
            ),
            encoding="utf-8",
        )