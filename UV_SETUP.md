# UV Package Manager Setup Guide

## What is UV?

UV is an extremely fast Python package installer and resolver, written in Rust. It's designed as a drop-in replacement for pip and pip-tools, but **much faster**.

**Benefits**:
- ⚡ 10-100x faster than pip
- 🔒 Reliable dependency resolution
- 🎯 Compatible with pip/requirements.txt
- 🚀 Built-in virtual environment management

---

## Installation

### Windows (PowerShell)

```powershell
# Install UV
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Linux/macOS

```bash
# Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Alternative: Using pip

```bash
pip install uv
```

### Verify Installation

```bash
uv --version
```

---

## Using UV with This Project

### 1. Create Virtual Environment

```bash
# Navigate to project directory
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"

# Create virtual environment with UV
uv venv
```

This creates a `.venv` directory with Python 3.13.

### 2. Activate Virtual Environment

**Windows (PowerShell)**:
```powershell
.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt)**:
```cmd
.venv\Scripts\activate.bat
```

**Linux/macOS**:
```bash
source .venv/bin/activate
```

### 3. Install Project (if needed)

Since this project has **no external dependencies**, you don't need to install anything!

But if you want to install the project itself:

```bash
# Install in development mode
uv pip install -e .
```

### 4. Run the Application

```bash
# With virtual environment activated
python src/main.py

# Or use the installed command (if you installed with -e)
todo
```

---

## UV Commands Quick Reference

### Virtual Environment Management

```bash
# Create virtual environment
uv venv

# Create with specific Python version
uv venv --python 3.13

# Remove virtual environment
rm -rf .venv
```

### Package Management

```bash
# Install a package
uv pip install <package>

# Install from requirements.txt
uv pip install -r requirements.txt

# Uninstall a package
uv pip uninstall <package>

# List installed packages
uv pip list

# Show package info
uv pip show <package>

# Freeze dependencies
uv pip freeze > requirements.txt
```

### Running Python

```bash
# Run Python with UV (auto-creates venv if needed)
uv run python src/main.py

# Run a script
uv run script.py
```

---

## Project Structure with UV

```
Hackathone II Phase I/
├── .venv/                    # Virtual environment (created by uv venv)
├── src/
│   ├── main.py
│   ├── models.py
│   ├── storage.py
│   ├── operations.py
│   └── ui.py
├── tests/
│   └── manual_test_checklist.md
├── pyproject.toml            # Project metadata and dependencies
├── .python-version           # Python version (3.13)
├── .gitignore                # Ignores .venv/
├── README.md
└── UV_SETUP.md               # This file
```

---

## Why UV for This Project?

1. **Fast Setup**: Create venv in < 1 second
2. **No Dependencies**: This project uses standard library only
3. **Future-Proof**: Easy to add dependencies later if needed
4. **Cross-Platform**: Works on Windows, Linux, macOS
5. **Industry Standard**: Modern Python best practice

---

## Workflow Example

### First Time Setup

```bash
# 1. Install UV (one-time)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# 2. Navigate to project
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"

# 3. Create virtual environment
uv venv

# 4. Activate it
.venv\Scripts\Activate.ps1

# 5. Run the app
python src/main.py
```

### Daily Usage

```bash
# Navigate to project
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"

# Activate venv
.venv\Scripts\Activate.ps1

# Run app
python src/main.py
```

### Quick Run (without activation)

```bash
# UV can run directly without activation
uv run python src/main.py
```

---

## Adding Dependencies (Future)

If you want to add dependencies in the future:

### 1. Update pyproject.toml

```toml
[project]
dependencies = [
    "requests>=2.31.0",
    "rich>=13.7.0",
]
```

### 2. Install Dependencies

```bash
# Install all dependencies
uv pip install -e .

# Or install specific package
uv pip install requests
```

### 3. Generate requirements.txt (optional)

```bash
uv pip freeze > requirements.txt
```

---

## Comparison: pip vs UV

| Feature | pip | UV |
|---------|-----|-----|
| Install speed | Slow | **10-100x faster** |
| Dependency resolution | Can fail | **Always resolves** |
| Virtual env creation | `python -m venv` | `uv venv` (faster) |
| Cache | Limited | **Aggressive caching** |
| Written in | Python | **Rust** |
| Compatibility | Standard | **Drop-in replacement** |

---

## Troubleshooting

### Issue: UV not found after installation

**Solution**: Restart terminal or add to PATH manually:
```powershell
# Windows: Add to PATH
$env:Path += ";$env:USERPROFILE\.cargo\bin"
```

### Issue: Permission denied on Windows

**Solution**: Run PowerShell as Administrator:
```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue: Virtual environment not activating

**Solution**: Use full path:
```bash
C:\Users\DELL\Desktop\Hackathone II Phase I\.venv\Scripts\Activate.ps1
```

---

## Resources

- **UV Documentation**: https://github.com/astral-sh/uv
- **UV Installation**: https://astral.sh/uv
- **Python Packaging**: https://packaging.python.org/

---

## Summary

✅ UV installed
✅ pyproject.toml created
✅ .python-version set (3.13)
✅ Ready to create virtual environment

**Next Steps**:
1. Install UV: `powershell -c "irm https://astral.sh/uv/install.ps1 | iex"`
2. Create venv: `uv venv`
3. Activate: `.venv\Scripts\Activate.ps1`
4. Run app: `python src/main.py`

---

**Happy Coding with UV! 🚀**
