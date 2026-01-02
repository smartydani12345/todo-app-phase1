# Implementation Plan: Phase I Todo App

**Branch**: `002-robotics-fundamentals` | **Date**: 2026-01-02 | **Spec**: [../specs/001-requirements-spec.md](../specs/001-requirements-spec.md)
**Input**: Feature specification from `specs/001-requirements-spec.md`

## Summary

This plan details the architecture for a command-line todo list application with in-memory storage. The application provides an interactive menu system for managing tasks with 5 core operations: Add, View, Update, Delete, and Toggle completion status. The system uses Python 3.13+ standard library only, with no persistent storage or external dependencies.

**Technical Approach**: Modular design with clear separation between UI layer, business logic, and data storage. Use of Python data classes for type safety, in-memory dictionary for fast task lookups, and a dedicated UI module for all console interactions.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Standard library only (dataclasses, typing, sys)
**Storage**: In-memory dictionary (task_id -> Task object)
**Testing**: Manual testing against acceptance criteria checklist
**Target Platform**: Cross-platform command-line (Windows, Linux, macOS)
**Project Type**: Single application with modular structure
**Performance Goals**:
- Menu display: < 100ms
- Task operations: < 50ms
- List display: < 200ms for 100 tasks
**Constraints**:
- No persistent storage (files/databases)
- No external dependencies
- Standard library only
- In-memory data lifetime only
**Scale/Scope**:
- Single-user, single-session application
- Expected: 1-100 tasks per session
- 3 core modules (~300-400 LOC total)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

✅ **Spec-Driven Development**: Following Spec → Plan → Tasks → Implement workflow
✅ **Clean Code**: Will use type hints, docstrings, PEP 8 compliance
✅ **Test-First**: Manual testing checklist defined in specification
✅ **In-Memory Storage**: Using Python dict, no persistence
✅ **CLI Excellence**: Interactive menu with clear feedback
✅ **Complete Features**: All 5 features fully specified
✅ **Technology Stack**: Python 3.13+, standard library only
✅ **No External Dependencies**: Zero external packages

**Result**: All constitutional principles satisfied. No violations to justify.

## Project Structure

### Documentation (this feature)

```text
specs/
└── 001-requirements-spec.md  # Complete requirements specification

plans/
└── 001-architecture-plan.md  # This file

tasks/
└── 001-implementation-tasks.md  # To be created by /sp.tasks

history/
└── prompts/
    ├── constitution/
    │   └── 001-initialize-project-constitution.constitution.prompt.md
    └── general/
```

### Source Code (repository root)

```text
src/
├── main.py              # Application entry point and main loop
├── models.py            # Task data model (Task dataclass)
├── storage.py           # In-memory storage manager (TaskStorage class)
├── operations.py        # Business logic for CRUD operations
└── ui.py                # CLI interface and user interaction functions

tests/
└── manual_test_checklist.md  # Manual testing procedures
```

**Structure Decision**: Single-project structure selected because this is a standalone CLI application with no web/mobile components. All modules are co-located in `src/` directory for simplicity. Clear separation of concerns with dedicated modules for models, storage, business logic, and UI.

## Complexity Tracking

**No violations detected.** All constitutional requirements are satisfied by the proposed architecture.

---

## Architectural Decisions

### 1. Module Architecture

**Decision**: 5-module architecture with clear separation of concerns

**Modules**:
1. **models.py**: Data structures
   - `Task` dataclass with id, title, description, completed fields
   - Type definitions and validation constants

2. **storage.py**: Data management
   - `TaskStorage` class managing in-memory dictionary
   - Auto-incrementing ID generation
   - CRUD method implementations

3. **operations.py**: Business logic
   - High-level operations (add_task, update_task, etc.)
   - Input validation and business rules
   - Error handling and result objects

4. **ui.py**: User interface
   - Menu display and input collection
   - Task formatting and display
   - User prompts and feedback messages

5. **main.py**: Application orchestration
   - Main menu loop
   - Command routing
   - Application lifecycle management

**Rationale**:
- Clear boundaries between concerns enable independent testing
- UI changes don't affect business logic
- Storage implementation can be swapped without changing operations
- Each module has single responsibility

**Trade-offs**:
- More files than single-file solution
- Benefits: Better maintainability, testability, readability
- Costs: Minimal (5 small files vs 1 large file)

---

### 2. Data Structure Choice

**Decision**: Use Python `dict[int, Task]` for in-memory storage

**Alternatives Considered**:
1. **List of Task objects**: Simple but O(n) lookup by ID
2. **Dict with ID keys**: O(1) lookup, current choice
3. **Custom Task manager class with list**: Added complexity, no benefit

**Selected**: Dictionary approach

**Rationale**:
- O(1) task lookup by ID (critical for update, delete, toggle operations)
- Natural fit for unique ID requirements
- Efficient for expected scale (1-100 tasks)
- Simple to implement and understand

**Implementation Details**:
```python
# In storage.py
class TaskStorage:
    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1
```

---

### 3. Task Model Design

**Decision**: Use Python `@dataclass` for Task entity

**Model Structure**:
```python
@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False
```

**Rationale**:
- Automatic `__init__`, `__repr__`, `__eq__` methods
- Type hints built-in
- Immutability options if needed (frozen=True)
- Clear, self-documenting structure
- PEP 557 compliant

**Validation Strategy**:
- Length validation in operations layer, not model
- Model remains simple data container
- Business rules enforced at operation boundaries

---

### 4. Error Handling Strategy

**Decision**: Use return value pattern with success/error indicators

**Approach**:
```python
# Operations return tuple: (success: bool, message: str, data: Optional[Task])
def add_task(title: str, description: str) -> tuple[bool, str, Optional[Task]]:
    if not title.strip():
        return (False, "✗ Error: Task title cannot be empty.", None)
    # ... validation
    task = storage.create_task(title, description)
    return (True, f"✓ Task #{task.id} added successfully!", task)
```

**Rationale**:
- Explicit success/failure states
- Consistent error message formatting
- Allows main loop to handle display
- No exceptions for expected validation failures
- Matches CLI-friendly approach

**Error Categories**:
1. **Validation errors**: Empty title, length violations → error messages
2. **Not found errors**: Invalid task ID → error messages
3. **User cancellation**: Delete confirmation → warning messages

---

### 5. User Interface Design

**Decision**: Single-screen menu with immediate feedback

**Menu Flow**:
```
Display Menu → Get Choice → Execute Operation → Show Result → Return to Menu
```

**Display Conventions**:
- ✓ for success messages
- ✗ for error messages
- ⚠ for warnings
- Clear visual separators (=== headers ===)
- Consistent indentation for task descriptions

**Input Validation**:
- Type checking (integer for menu choices, IDs)
- Range checking (menu: 0-5)
- Length checking (title: 1-200, description: 0-1000)
- Whitespace stripping

---

### 6. ID Generation Strategy

**Decision**: Auto-incrementing integer starting from 1, never reuse

**Implementation**:
```python
class TaskStorage:
    def __init__(self):
        self._next_id = 1

    def create_task(self, title: str, description: str) -> Task:
        task = Task(id=self._next_id, title=title, description=description)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task
```

**Rationale**:
- Simple, predictable ID sequence
- No reuse prevents confusion
- User-friendly sequential numbers
- No need for UUID complexity
- Matches user mental model

---

## Non-Functional Requirements

### Performance

**Target Metrics**:
- Menu render: < 100ms
- Task operations: < 50ms each
- List all tasks: < 200ms for 100 tasks

**Strategy**:
- Dictionary lookups provide O(1) access
- Minimal computation in display loop
- No I/O operations (in-memory only)
- Python 3.13+ performance improvements

**Expected Reality**: All operations will be instantaneous (<10ms) at target scale.

---

### Usability

**Principles**:
1. **Clear Prompts**: Every input request explains what's expected
2. **Immediate Feedback**: Every action produces confirmation/error message
3. **Forgiving Input**: Strip whitespace, case-insensitive confirmations
4. **Visible State**: Status indicators (✓/✗) show task completion
5. **Escape Hatches**: Press Enter to skip optional fields, 'n' to cancel deletions

**Error Message Format**:
- Template: `✗ Error: [Clear description of problem]`
- Always actionable: Tell user what to do differently
- Specific: "Title must be 200 characters or less" not "Invalid input"

---

### Maintainability

**Code Quality Standards**:
- Type hints on all function signatures
- Docstrings with Args/Returns/Raises sections
- PEP 8 compliance (verified before submission)
- Functions under 20 lines where possible
- Meaningful names (no abbreviations except ID)

**Testing Strategy**:
- Manual test checklist covering all features
- Test each error condition
- Test edge cases (empty lists, max lengths)
- Validation before delivery

---

## Interface Contracts

### 1. TaskStorage Interface

**Public Methods**:

```python
class TaskStorage:
    def create_task(self, title: str, description: str) -> Task:
        """Create new task with auto-generated ID."""

    def get_task(self, task_id: int) -> Optional[Task]:
        """Retrieve task by ID. Returns None if not found."""

    def get_all_tasks(self) -> list[Task]:
        """Return all tasks in ID order."""

    def update_task(self, task_id: int, title: Optional[str],
                    description: Optional[str]) -> bool:
        """Update task fields. Returns True if successful."""

    def delete_task(self, task_id: int) -> bool:
        """Remove task. Returns True if existed and removed."""

    def toggle_complete(self, task_id: int) -> bool:
        """Toggle completion status. Returns True if successful."""
```

**Guarantees**:
- IDs never reused during application lifetime
- IDs auto-increment from 1
- get_all_tasks() returns sorted by ID
- All methods are O(1) except get_all_tasks() which is O(n log n)

---

### 2. Operations Interface

**Public Functions**:

```python
def add_task(storage: TaskStorage, title: str,
             description: str) -> tuple[bool, str, Optional[Task]]:
    """Add new task with validation."""

def view_all_tasks(storage: TaskStorage) -> tuple[bool, str, list[Task]]:
    """Get all tasks for display."""

def update_task(storage: TaskStorage, task_id: int,
                new_title: Optional[str],
                new_description: Optional[str]) -> tuple[bool, str, Optional[Task]]:
    """Update existing task with validation."""

def delete_task(storage: TaskStorage, task_id: int) -> tuple[bool, str]:
    """Delete task by ID."""

def toggle_task_completion(storage: TaskStorage,
                           task_id: int) -> tuple[bool, str, Optional[Task]]:
    """Toggle task completion status."""
```

**Return Contract**: All operations return `(success, message, optional_data)`
- success: bool indicating if operation succeeded
- message: User-friendly feedback string with ✓/✗/⚠ prefix
- optional_data: Task object or None (for display purposes)

---

### 3. UI Interface

**Public Functions**:

```python
def display_menu() -> None:
    """Show main menu options."""

def get_menu_choice() -> int:
    """Get and validate user menu selection (0-5)."""

def display_task(task: Task) -> None:
    """Print formatted task with status indicator."""

def display_all_tasks(tasks: list[Task]) -> None:
    """Print formatted list of all tasks with summary."""

def get_task_input() -> tuple[str, str]:
    """Prompt for and return task title and description."""

def get_task_id_input(prompt: str) -> Optional[int]:
    """Get and validate task ID from user."""

def get_confirmation(prompt: str) -> bool:
    """Get yes/no confirmation from user."""

def show_message(message: str) -> None:
    """Display formatted message to user."""
```

**UI Conventions**:
- All prompts end with ": "
- All user input validated before returning
- Invalid input shows error and re-prompts
- Empty state messages for zero tasks

---

## Data Flow

### Typical Operation Flow (Add Task Example)

```
User at Menu
    ↓
main.py: get_menu_choice() → "1"
    ↓
ui.py: get_task_input() → (title, description)
    ↓
operations.py: add_task(storage, title, description)
    ↓ validates input
    ↓ calls storage.create_task()
    ↓
storage.py: creates Task with new ID
    ↓ returns Task
    ↓
operations.py: returns (True, "✓ Task #1 added!", task)
    ↓
ui.py: show_message("✓ Task #1 added!")
    ↓
main.py: returns to menu
```

### Error Flow (Invalid Input Example)

```
User enters empty title
    ↓
operations.py: add_task() validates
    ↓ detects empty title
    ↓ returns (False, "✗ Error: Task title cannot be empty.", None)
    ↓
ui.py: show_message("✗ Error: ...")
    ↓
main.py: returns to menu
```

---

## Testing Strategy

### Manual Test Checklist

**Approach**: Comprehensive manual testing against specification checklist before delivery.

**Test Categories**:
1. **Feature Tests**: Each of 5 features with happy path
2. **Validation Tests**: All error conditions for each feature
3. **Edge Cases**: Empty lists, boundary lengths, ID sequences
4. **Navigation Tests**: Menu choices, invalid inputs, exit flow

**Checklist Location**: `tests/manual_test_checklist.md`

**Acceptance Criteria**: All checklist items must pass before delivery.

---

## Implementation Order

### Dependency-Ordered Phases

**Phase 1: Foundation**
1. models.py - Task dataclass
2. storage.py - TaskStorage class with all methods

**Phase 2: Business Logic**
3. operations.py - All 5 operation functions

**Phase 3: User Interface**
4. ui.py - All display and input functions

**Phase 4: Integration**
5. main.py - Main loop and menu routing

**Phase 5: Validation**
6. Manual testing against checklist

**Rationale**: Bottom-up approach allows testing each layer before building on it.

---

## Risk Analysis

### Risk 1: Input Validation Complexity

**Description**: Many validation rules across different inputs
**Probability**: High (implementation complexity)
**Impact**: Medium (bugs in validation logic)
**Mitigation**:
- Centralize validation in operations layer
- Test all edge cases explicitly
- Use type hints to catch errors early

### Risk 2: ID Management Bugs

**Description**: Off-by-one errors, ID reuse, collision issues
**Probability**: Low (simple counter pattern)
**Impact**: High (data integrity issues)
**Mitigation**:
- Use well-tested pattern (counter increment)
- Test ID sequence explicitly
- Never decrement counter

### Risk 3: Menu Loop Infinite Loop

**Description**: Exit condition not properly handled
**Probability**: Low (simple while loop)
**Impact**: Medium (user cannot exit app)
**Mitigation**:
- Explicit exit condition (choice == 0)
- Test exit flow explicitly
- Graceful termination message

---

## Architectural Decision Records (ADR)

**ADR Recommendation**: No significant architectural decisions requiring ADR documentation at this stage. All decisions are straightforward applications of Python best practices for a simple CLI application. If future phases introduce complexity (e.g., persistent storage, multi-user support), ADRs should be created.

**Decision Matrix for ADR**:
- ✅ Impact: Long-term? → No (single-phase project)
- ✅ Alternatives: Multiple viable options? → No (clear best practices)
- ✅ Scope: Cross-cutting? → Limited (single app)

**Conclusion**: ADR not required for this phase.

---

## Approval Checklist

Before proceeding to task breakdown phase:

- [x] All 5 features have architectural approach defined
- [x] Module structure documented with responsibilities
- [x] Data structures specified (Task, storage dict)
- [x] Interface contracts defined for all modules
- [x] Error handling strategy documented
- [x] Non-functional requirements addressed
- [x] Implementation order determined
- [x] Risks identified and mitigated
- [x] Constitution compliance verified
- [x] No external dependencies introduced

**Status**: ⏳ Awaiting User Approval

Once approved, proceed to Task Breakdown Phase:
→ `/sp.tasks` to generate `tasks/001-implementation-tasks.md`

---

**End of Architecture Plan**
