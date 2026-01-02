# Phase I: Todo In-Memory Python Console App

A command-line todo list manager built with Python 3.13+ demonstrating Spec-Driven Development (SDD) methodology using Claude Code and Spec-Kit Plus.

## Overview

This application provides an interactive menu-driven interface for managing tasks with full CRUD operations, all running in-memory without persistent storage.

## Features

- ✅ **Add Task**: Create tasks with title and optional description
- 📋 **View All Tasks**: List all tasks with status indicators (✓/✗)
- ✏️ **Update Task**: Modify task title and/or description
- 🗑️ **Delete Task**: Remove tasks with confirmation prompt
- ☑️ **Toggle Completion**: Mark tasks as complete or incomplete

## Requirements

- **Python 3.13+** (Required)
- **Standard Library Only** (No external dependencies)
- **UV Package Manager** (Optional, recommended for virtual environment)

## Installation

### Option 1: Quick Start (No Virtual Environment)

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd "Hackathone II Phase I"
   ```

2. **Verify Python version**:
   ```bash
   python --version
   # Should show Python 3.13 or higher
   ```

3. **Run directly**:
   ```bash
   python src/main.py
   ```

### Option 2: Using UV Package Manager (Recommended)

UV is an extremely fast Python package manager (10-100x faster than pip).

1. **Install UV** (one-time):
   ```powershell
   # Windows PowerShell
   powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

   # Linux/macOS
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. **Setup project with UV**:
   ```bash
   cd "Hackathone II Phase I"

   # Create virtual environment
   uv venv

   # Activate (Windows)
   .venv\Scripts\Activate.ps1

   # Activate (Linux/macOS)
   source .venv/bin/activate
   ```

3. **Run the application**:
   ```bash
   python src/main.py

   # Or use UV directly (no activation needed)
   uv run python src/main.py
   ```

For detailed UV setup instructions, see [UV_SETUP.md](UV_SETUP.md).

## Usage

**Run the application**:
```bash
python src/main.py
```

**Interactive Menu**:
```
========================================
        TODO LIST MANAGER
========================================

1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
0. Exit

Enter your choice: _
```

## Examples

### Adding a Task
```
Enter your choice: 1
Enter task title: Complete project specification
Enter task description (optional, press Enter to skip): Write detailed requirements
✓ Task #1 added successfully!
```

### Viewing Tasks
```
Enter your choice: 2

=== All Tasks ===

[1] ✗ Complete project specification
    Write detailed requirements

[2] ✓ Setup development environment
    Install Python 3.13 and tools

Total: 2 tasks (1 completed, 1 pending)
```

### Updating a Task
```
Enter your choice: 3
Enter task ID to update: 1

Current task:
[1] ✗ Complete project specification
    Write detailed requirements

Enter new title (press Enter to keep current): Finish project specification
Enter new description (press Enter to keep current):
✓ Task #1 updated successfully!
```

### Deleting a Task
```
Enter your choice: 4
Enter task ID to delete: 2

Task to delete:
[2] ✓ Setup development environment
    Install Python 3.13 and tools

Are you sure you want to delete this task? (y/n): y
✓ Task #2 deleted successfully!
```

### Toggling Completion
```
Enter your choice: 5
Enter task ID to toggle status: 1
✓ Task #1 marked as complete!

[1] ✓ Finish project specification
    Write detailed requirements
```

## Project Structure

```
.
├── src/
│   ├── main.py           # Application entry point
│   ├── models.py         # Task data model
│   ├── storage.py        # In-memory storage manager
│   ├── operations.py     # Business logic
│   └── ui.py             # User interface
├── tests/
│   └── manual_test_checklist.md
├── specs/
│   └── 001-requirements-spec.md
├── plans/
│   └── 001-architecture-plan.md
├── tasks/
│   └── 001-implementation-tasks.md
├── .specify/
│   └── memory/
│       └── constitution.md
├── CLAUDE.md
└── README.md
```

## Technical Details

### Architecture
- **Models Layer**: Task dataclass with validation constants
- **Storage Layer**: In-memory dictionary with O(1) lookup by ID
- **Operations Layer**: Business logic with input validation
- **UI Layer**: Console interaction and display formatting
- **Main**: Application orchestration and menu loop

### Data Model
Each task has:
- `id` (int): Auto-incrementing unique identifier
- `title` (str): Required, 1-200 characters
- `description` (str): Optional, 0-1000 characters
- `completed` (bool): Default False

### Constraints
- **In-memory only**: Data persists only during application runtime
- **No persistence**: All data lost when application exits
- **Standard library only**: No external dependencies required
- **Single-user**: Designed for one user per session

## Development

This project follows **Spec-Driven Development (SDD)** methodology:

1. **Specification** → Define requirements (`specs/001-requirements-spec.md`)
2. **Planning** → Design architecture (`plans/001-architecture-plan.md`)
3. **Tasks** → Break into actionable steps (`tasks/001-implementation-tasks.md`)
4. **Implementation** → Build via Claude Code (100% AI-generated)

### Testing

Manual testing checklist available in `tests/manual_test_checklist.md`.

Run through all test scenarios to verify functionality:
- Add task scenarios (valid, invalid, edge cases)
- View tasks (empty, single, multiple)
- Update task scenarios
- Delete task scenarios (confirm, cancel)
- Toggle completion scenarios
- Menu navigation and error handling

## Constitution

Project principles are defined in `.specify/memory/constitution.md`:
- Spec-Driven Development (NON-NEGOTIABLE)
- Clean Code and Python Best Practices
- Test-First Development
- In-Memory Storage Constraint
- Command-Line Interface Excellence
- Complete Feature Implementation

## Code Quality

- **PEP 8 Compliant**: Follows Python style guidelines
- **Type Hints**: All functions fully annotated
- **Docstrings**: Complete documentation for all modules
- **Modular Design**: Clear separation of concerns
- **Error Handling**: User-friendly messages for all error conditions

## Limitations

- Data is **not persistent** - all tasks lost on exit
- **Single session** - no multi-user support
- **No file I/O** - cannot save/load tasks
- **No scheduling** - no reminders or due dates
- **No categories** - no task organization beyond completion status

## License

This project is created as part of a hackathon demonstration.

## Acknowledgments

Built with:
- **Claude Code**: AI-powered development tool
- **Spec-Kit Plus**: Spec-Driven Development framework
- **Python 3.13+**: Modern Python features

---

**Version**: 1.0.0
**Date**: 2026-01-02
**Status**: Complete and Functional
