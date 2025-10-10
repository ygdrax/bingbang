# Bingbang

A modern Python project scaffolding tool that creates comprehensive project structures with all the essential development tools you need.

## Features

Bingbang creates Python projects with:

- **Modern Project Structure** - Well-organized package layout
- **Code Quality Tools** - Ruff linting and formatting
- **Security Scanning** - Bandit for security issues, Gitleaks for secrets
- **Testing Setup** - pytest with coverage reporting
- **CI/CD Pipeline** - GitHub Actions for testing, building, and releasing
- **Dependency Management** - Dependabot for automated updates
- **Pre-commit Hooks** - Automated code quality checks
- **Type Checking** - mypy for static type analysis
- **Development Tools** - Comprehensive Makefile with common tasks
- **Documentation Ready** - Structured for easy documentation generation

## Quick Start

### Installation

```bash
# Install bingbang
uv add bingbang
```

### Creating a New Project

```bash
# Create a virtual environment (if not already done)
uv venv

# Create a new project
bingbang init my-awesome-project

# Navigate to the project
cd my-awesome-project

# Activate virtual environment
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\activate     # Windows

# Install development dependencies
uv pip install -e ".[dev]"

# Install pre-commit hooks
make install-dev
pre-commit install

# Run tests to verify everything works
make test

# Check code quality
make check
```

## Usage

### Interactive Mode

Run `bingbang init` without arguments for an interactive setup:

```bash
bingbang init
```

### Command Line Options

```bash
bingbang init my-project \
  --author "Your Name" \
  --email "your.email@example.com" \
  --description "A fantastic Python project" \
  --github "yourusername" \
  --python "3.9" \
  --force
```

### Available Commands

```bash
bingbang init [PROJECT_NAME]    # Create a new project
bingbang version                # Show version
bingbang --help                 # Show help
```

## Generated Project Structure

```
my-project/
├── my_project/            # Main package
│   └── __init__.py
├── tests/                 # Test files
│   ├── __init__.py
│   └── test_basic.py
├── .github/
│   ├── workflows/
│   │   ├── ci.yml         # CI pipeline
│   │   └── release.yml    # Release pipeline
│   └── dependabot.yml     # Dependency updates
├── .pre-commit-config.yaml # Pre-commit configuration
├── .gitignore             # Python gitignore
├── gitleaks.toml          # Gitleaks configuration
├── Makefile               # Development commands
├── pyproject.toml         # Project configuration
└── README.md              # Project documentation
```

## Generated Makefile Commands

Every generated project includes a comprehensive Makefile:

```bash
make help          # Show all available commands
make install       # Install package
make install-dev   # Install with development dependencies
make test          # Run tests
make test-cov      # Run tests with coverage
make lint          # Run linting (ruff)
make format        # Format code (ruff)
make type-check    # Run type checking (mypy)
make security      # Run security checks (bandit)
make gitleaks      # Run gitleaks security scan
make check         # Run all checks
make clean         # Clean cache and build artifacts
make pre-commit    # Run pre-commit hooks
```

## Development Workflow

The generated projects support a complete development workflow:

1. **Code Quality**: Ruff for linting and formatting
2. **Type Safety**: mypy for static type checking
3. **Security**: Bandit for security issues, Gitleaks for secrets
4. **Testing**: pytest with coverage reporting
5. **Automation**: Pre-commit hooks run checks automatically
6. **CI/CD**: GitHub Actions for testing and releasing
7. **Dependencies**: Dependabot keeps dependencies updated

## CI/CD Pipeline

Generated projects include GitHub Actions workflows:

- **CI Pipeline** (`ci.yml`):
  - Tests across multiple Python versions (3.8-3.12)
  - Code quality checks (ruff, mypy, bandit)
  - Security scanning (gitleaks)
  - Coverage reporting

- **Release Pipeline** (`release.yml`):
  - Automated releases on tag push
  - Package building and publishing
  - GitHub release creation

## Technology Stack

- **CLI Framework**: [Typer](https://typer.tiangolo.com/) - Modern CLI framework
- **Template Engine**: [Jinja2](https://jinja.palletsprojects.com/) - Powerful templating
- **Code Quality**: [Ruff](https://github.com/astral-sh/ruff) - Fast Python linter and formatter
- **Security**: [Bandit](https://github.com/PyCQA/bandit) & [Gitleaks](https://github.com/gitleaks/gitleaks)
- **Testing**: [pytest](https://pytest.org/) - Modern testing framework
- **Type Checking**: [mypy](https://mypy.readthedocs.io/) - Static type checker
- **Package Management**: [uv](https://github.com/astral-sh/uv) - Fast Python package installer

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests (`make test`)
5. Run quality checks (`make check`)
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Inspired by [cookiecutter](https://github.com/cookiecutter/cookiecutter)
- Built with modern Python tooling
- Follows Python packaging best practices
