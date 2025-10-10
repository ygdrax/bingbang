"""Test the bingbang CLI."""

import tempfile
from pathlib import Path
from typer.testing import CliRunner

from bingbang.cli import app


def test_version_command():
    """Test the version command."""
    runner = CliRunner()
    result = runner.invoke(app, ["version"])
    assert result.exit_code == 0
    assert "bingbang version" in result.stdout


def test_init_command_with_args():
    """Test the init command with command line arguments."""
    runner = CliRunner()
    
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        project_name = "test-project"
        
        # Change to temp directory
        original_cwd = Path.cwd()
        import os
        os.chdir(temp_path)
        
        try:
            result = runner.invoke(app, [
                "init", project_name,
                "--author", "Test Author",
                "--email", "test@example.com", 
                "--description", "A test project",
                "--github", "testuser",
                "--python", "3.9",
                "--force"
            ])
            
            assert result.exit_code == 0
            assert "Successfully created project" in result.stdout
            
            # Check that project directory was created
            project_path = temp_path / project_name
            assert project_path.exists()
            assert project_path.is_dir()
            
            # Check that key files were created
            assert (project_path / "pyproject.toml").exists()
            assert (project_path / "README.md").exists()
            assert (project_path / ".gitignore").exists()
            assert (project_path / "Makefile").exists()
            
        finally:
            os.chdir(original_cwd)


def test_cli_help():
    """Test that the CLI help works."""
    runner = CliRunner()
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "bingbang" in result.stdout
    assert "init" in result.stdout