"""Main CLI application for bingbang."""

import os
import shutil
from pathlib import Path
from typing import Optional

import typer
from jinja2 import Environment, FileSystemLoader

from bingbang.project_generator import ProjectGenerator

app = typer.Typer(
    name="bingbang",
    help="A modern Python project scaffolding tool",
    add_completion=False,
)


@app.command()
def init(
    project_name: Optional[str] = typer.Argument(
        None, help="Name of the project to create"
    ),
    author: Optional[str] = typer.Option(
        None, "--author", "-a", help="Project author name"
    ),
    email: Optional[str] = typer.Option(
        None, "--email", "-e", help="Project author email"
    ),
    description: Optional[str] = typer.Option(
        None, "--description", "-d", help="Project description"
    ),
    github_username: Optional[str] = typer.Option(
        None, "--github", "-g", help="GitHub username"
    ),
    python_version: str = typer.Option(
        "3.8", "--python", "-p", help="Minimum Python version"
    ),
    force: bool = typer.Option(
        False, "--force", "-f", help="Overwrite existing directory"
    ),
) -> None:
    """Initialize a new Python project with modern tooling."""
    
    if not project_name:
        project_name = typer.prompt("Project name")
    
    if not author:
        author = typer.prompt("Author name", default="Your Name")
    
    if not email:
        email = typer.prompt("Author email", default="your.email@example.com")
    
    if not description:
        description = typer.prompt("Project description", default=f"A Python project named {project_name}")
    
    if not github_username:
        github_username = typer.prompt("GitHub username", default="yourusername")
    
    project_path = Path.cwd() / project_name
    
    if project_path.exists() and not force:
        if not typer.confirm(f"Directory '{project_name}' already exists. Continue?"):
            typer.echo("Aborted.")
            raise typer.Exit(1)
    
    generator = ProjectGenerator()
    
    try:
        generator.create_project(
            project_name=project_name,
            project_path=project_path,
            author=author,
            email=email,
            description=description,
            github_username=github_username,
            python_version=python_version,
        )
        
        typer.echo(f"Successfully created project '{project_name}'!")
        typer.echo(f"Project location: {project_path}")
        typer.echo("\nNext steps:")
        typer.echo(f"  cd {project_name}")
        typer.echo("  uv venv")
        typer.echo("  source .venv/bin/activate")
        typer.echo("  uv pip install -e .")
        typer.echo("  make install-dev")
        typer.echo("  pre-commit install")
        
    except OSError as e:
        typer.echo(f"Error creating project: {e}", err=True)
        raise typer.Exit(1)
    except Exception as e:
        typer.echo(f"Unexpected error creating project: {e}", err=True)
        raise typer.Exit(1)


@app.command()
def version() -> None:
    """Show the version of bingbang."""
    from bingbang import __version__
    typer.echo(f"bingbang version: {__version__}")


if __name__ == "__main__":
    app()