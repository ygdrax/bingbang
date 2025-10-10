"""Project generator for bingbang."""

import os
import shutil
from datetime import datetime
from pathlib import Path
from typing import Dict, Any

from jinja2 import Environment, FileSystemLoader


class ProjectGenerator:
    """Generates a complete Python project structure."""
    
    def __init__(self):
        """Initialize the project generator."""
        self.template_dir = Path(__file__).parent / "templates"
        self.env = Environment(
            loader=FileSystemLoader(self.template_dir),
            trim_blocks=True,
            lstrip_blocks=True,
            # Use different delimiters to avoid conflicts with GitHub Actions syntax
            variable_start_string='{{',
            variable_end_string='}}',
            block_start_string='{%',
            block_end_string='%}',
        )
    
    def create_project(
        self,
        project_name: str,
        project_path: Path,
        author: str,
        email: str,
        description: str,
        github_username: str,
        python_version: str,
    ) -> None:
        """Create a new Python project with all the modern tooling."""
        
        # Prepare template context
        context = {
            "project_name": project_name,
            "project_slug": project_name.lower().replace("-", "_").replace(" ", "_"),
            "author": author,
            "email": email,
            "description": description,
            "github_username": github_username,
            "python_version": python_version,
            "year": str(datetime.now().year),
        }
        
        # Create project directory
        project_path.mkdir(parents=True, exist_ok=True)
        
        # Create directory structure
        self._create_directories(project_path, context)
        
        # Generate files from templates
        self._generate_files(project_path, context)
    
    def _create_directories(self, project_path: Path, context: Dict[str, Any]) -> None:
        """Create the project directory structure."""
        directories = [
            context["project_slug"],
            "tests",
            ".github/workflows",
        ]
        
        for directory in directories:
            (project_path / directory).mkdir(parents=True, exist_ok=True)
    
    def _generate_files(self, project_path: Path, context: Dict[str, Any]) -> None:
        """Generate all project files from templates."""
        
        # Files to generate from templates
        template_files = [
            ("pyproject.toml.j2", "pyproject.toml"),
            ("README.md.j2", "README.md"),
            ("gitignore.j2", ".gitignore"),
            ("pre-commit-config.yaml.j2", ".pre-commit-config.yaml"),
            ("dependabot.yml.j2", ".github/dependabot.yml"),
            ("ci.yml.j2", ".github/workflows/ci.yml"),
            ("release.yml.j2", ".github/workflows/release.yml"),
            ("Makefile.j2", "Makefile"),
            ("gitleaks.toml.j2", "gitleaks.toml"),
            ("__init__.py.j2", f"{context['project_slug']}/__init__.py"),
            ("test_init.py.j2", "tests/__init__.py"),
            ("test_basic.py.j2", "tests/test_basic.py"),
        ]
        
        for template_file, output_file in template_files:
            try:
                template = self.env.get_template(template_file)
                content = template.render(**context)
                
                output_path = project_path / output_file
                output_path.parent.mkdir(parents=True, exist_ok=True)
                
                with open(output_path, "w", encoding="utf-8") as f:
                    f.write(content)
                    
            except OSError as e:
                print(f"Warning: Could not generate {output_file}: {e}")
                continue
            except Exception as e:
                print(f"Warning: Unexpected error generating {output_file}: {e}")
                continue
