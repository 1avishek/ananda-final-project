# 🎓 Ananda Final Project

A well-structured **Python project** following software engineering best practices, complete with automated documentation generation, unit testing, and code coverage reporting. Built as a final project with a clean architecture and professional tooling setup.

## 📌 Overview

This project serves as a comprehensive Python application with full documentation and test infrastructure. It uses `pdoc` for generating HTML documentation, `pytest` for testing, and `pytest-cov` for code coverage — all orchestrated through a `Makefile` for easy development workflows.

## 📁 Project Structure

```
ananda_final/
├── src/                  # Main application source code
├── tests/                # Unit tests
├── docs/                 # Generated HTML documentation (pdoc output)
├── resources/            # Project resources and assets
├── Makefile              # Build and development automation
├── conftest.py           # Pytest configuration
├── requirements.txt      # Python dependencies
├── assignment.md         # Assignment specification
└── readme.MD             # Original project readme
```

## 🚀 Features

- **Clean Architecture** — Well-organized `src/` module structure
- **Auto Documentation** — HTML docs generated with `pdoc`
- **Unit Testing** — Full test suite with `pytest`
- **Code Coverage** — HTML coverage reports with `pytest-cov`
- **Makefile Automation** — Simple commands for all development tasks

## 🛠️ Tech Stack

- **Python 3.9+** — Core language
- **pdoc** — Documentation generation
- **pytest** — Testing framework
- **pytest-cov** — Code coverage reporting
- **Make** — Build automation

## 🏃 Getting Started

```bash
# Clone the repository
git clone https://github.com/1avishek/ananda-final-project.git
cd ananda-final-project

# See all available commands
make help

# Install dependencies
make install-deps

# Run the application
make run

# Run tests with coverage
make test

# Generate documentation
make doc

# Clean generated files
make clean
```

## 📋 Available Make Commands

| Command | Description |
|---------|-------------|
| `make` or `make help` | Show all available commands |
| `make run` | Run the application |
| `make test` | Run tests and generate coverage report |
| `make doc` | Generate HTML documentation in `docs/` |
| `make install-deps` | Install all pip dependencies |
| `make clean` | Remove all generated files |

## 📄 License

MIT License
