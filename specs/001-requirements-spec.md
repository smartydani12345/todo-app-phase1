# Phase I: Todo In-Memory Python Console App - Requirements Specification

**Version**: 1.0.0
**Date**: 2026-01-02
**Status**: Draft - Awaiting Approval
**Author**: Claude Code (Spec-Driven Development Agent)

---

## 1. Overview

### 1.1 Purpose
This specification defines the complete requirements for a command-line todo list
application implemented in Python 3.13+ with in-memory storage. The application will
demonstrate Spec-Driven Development methodology using Claude Code and Spec-Kit Plus.

### 1.2 Scope
**In Scope:**
- Interactive command-line menu interface
- Five core CRUD operations for task management
- In-memory task storage using Python data structures
- User-friendly error handling and input validation
- Task status tracking (complete/incomplete)

**Out of Scope:**
- Persistent storage (database, files, etc.)
- Web or GUI interface
- User authentication or multi-user support
- Task scheduling or reminders
- Task categories or tags
- Data import/export functionality

### 1.3 Success Criteria
- All 5 features fully functional and tested
- Clean, readable, well-structured Python code
- User-friendly console experience
- Complete documentation and setup instructions
- 100% generated via Claude Code (no manual coding)

---

## 2. Data Model

### 2.1 Task Entity
Each task MUST have the following fields:

| Field         | Type    | Required | Default | Constraints                    |
|---------------|---------|----------|---------|--------------------------------|
| `id`          | `int`   | Yes      | Auto    | Unique, auto-increment from 1  |
| `title`       | `str`   | Yes      | None    | Non-empty string, max 200 chars|
| `description` | `str`   | No       | ""      | Optional, max 1000 chars       |
| `completed`   | `bool`  | Yes      | False   | True (✓) or False (✗)         |

### 2.2 Data Structure
Tasks MUST be stored in-memory using one of:
- Python `list` of task dictionaries
- Python `dict` with ID as key and task dict as value
- Custom Task class instances in a list

**Example Task Representation:**
```python
{
    "id": 1,
    "title": "Complete project specification",
    "description": "Write detailed requirements for Phase I todo app",
    "completed": False
}
```

### 2.3 ID Generation
- IDs MUST auto-increment starting from 1
- IDs MUST be unique and never reused during application runtime
- Deleted task IDs are NOT reused

---

## 3. Feature Requirements

### 3.1 Feature 1: Add Task

**Description:** Create a new task with title and optional description.

**User Flow:**
1. User selects "Add Task" from main menu
2. System prompts: "Enter task title: "
3. User enters title (required)
4. System prompts: "Enter task description (optional, press Enter to skip): "
5. User enters description or presses Enter
6. System creates task with auto-generated ID
7. System displays: "✓ Task #[ID] added successfully!"
8. System returns to main menu

**Inputs:**
- `title` (string, required): 1-200 characters
- `description` (string, optional): 0-1000 characters

**Outputs:**
- Success message with task ID
- Task added to in-memory storage

**Validation Rules:**
- Title MUST NOT be empty or whitespace-only
- Title MUST NOT exceed 200 characters
- Description MUST NOT exceed 1000 characters
- Leading/trailing whitespace SHOULD be stripped

**Error Handling:**
| Error Condition              | Error Message                                    |
|------------------------------|--------------------------------------------------|
| Empty title                  | "✗ Error: Task title cannot be empty."          |
| Title too long (>200 chars) | "✗ Error: Title must be 200 characters or less."|
| Description too long         | "✗ Error: Description must be 1000 characters or less."|

**Example Interaction:**
```
Enter task title: Write project README
Enter task description (optional, press Enter to skip): Document setup and usage instructions
✓ Task #1 added successfully!
```

---

### 3.2 Feature 2: View/List All Tasks

**Description:** Display all tasks with their details and status indicators.

**User Flow:**
1. User selects "View All Tasks" from main menu
2. System displays formatted list of all tasks
3. System returns to main menu

**Display Format:**
```
=== All Tasks ===

[1] ✗ Write project README
    Document setup and usage instructions

[2] ✓ Complete specification
    Finished writing detailed requirements

[3] ✗ Implement CLI menu
    (No description)

Total: 3 tasks (1 completed, 2 pending)
```

**Display Rules:**
- Each task shows: `[ID] [Status] Title`
- Status indicators: `✓` (completed) or `✗` (incomplete)
- Description shown on indented second line
- If no description: show "(No description)"
- Show summary: total tasks, completed count, pending count
- If no tasks exist: display "No tasks found. Add your first task!"

**Empty State:**
```
=== All Tasks ===
No tasks found. Add your first task!
```

---

### 3.3 Feature 3: Update Task

**Description:** Modify the title and/or description of an existing task.

**User Flow:**
1. User selects "Update Task" from main menu
2. System prompts: "Enter task ID to update: "
3. User enters task ID
4. System validates ID exists
5. System shows current task details
6. System prompts: "Enter new title (press Enter to keep current): "
7. User enters new title or presses Enter
8. System prompts: "Enter new description (press Enter to keep current): "
9. User enters new description or presses Enter
10. System updates task
11. System displays: "✓ Task #[ID] updated successfully!"
12. System returns to main menu

**Inputs:**
- `task_id` (integer, required): Must be valid existing task ID
- `new_title` (string, optional): 1-200 characters or Enter to skip
- `new_description` (string, optional): 0-1000 characters or Enter to skip

**Update Rules:**
- If user presses Enter for both fields, no changes are made
- Entering empty string for description removes description
- Title cannot be set to empty
- At least one field must be updated

**Validation Rules:**
- Task ID MUST exist
- New title (if provided) MUST NOT be empty or whitespace-only
- New title (if provided) MUST NOT exceed 200 characters
- New description (if provided) MUST NOT exceed 1000 characters

**Error Handling:**
| Error Condition              | Error Message                                    |
|------------------------------|--------------------------------------------------|
| Invalid task ID (non-number)| "✗ Error: Invalid task ID. Please enter a number."|
| Task ID does not exist      | "✗ Error: Task #[ID] not found."                |
| New title empty             | "✗ Error: Title cannot be empty."               |
| Title too long              | "✗ Error: Title must be 200 characters or less."|
| Description too long        | "✗ Error: Description must be 1000 characters or less."|
| No changes made             | "⚠ Warning: No changes were made."              |

**Example Interaction:**
```
Enter task ID to update: 1

Current task:
[1] ✗ Write project README
    Document setup and usage instructions

Enter new title (press Enter to keep current): Write comprehensive README
Enter new description (press Enter to keep current):
✓ Task #1 updated successfully!

Updated task:
[1] ✗ Write comprehensive README
    Document setup and usage instructions
```

---

### 3.4 Feature 4: Delete Task

**Description:** Remove a task permanently from the list by ID.

**User Flow:**
1. User selects "Delete Task" from main menu
2. System prompts: "Enter task ID to delete: "
3. User enters task ID
4. System validates ID exists
5. System shows task to be deleted
6. System prompts: "Are you sure you want to delete this task? (y/n): "
7. User confirms (y) or cancels (n)
8. If confirmed, system deletes task
9. System displays: "✓ Task #[ID] deleted successfully!"
10. System returns to main menu

**Inputs:**
- `task_id` (integer, required): Must be valid existing task ID
- `confirmation` (char, required): 'y' or 'n'

**Validation Rules:**
- Task ID MUST exist
- Confirmation MUST be 'y' or 'n' (case-insensitive)

**Error Handling:**
| Error Condition              | Error Message                                    |
|------------------------------|--------------------------------------------------|
| Invalid task ID (non-number)| "✗ Error: Invalid task ID. Please enter a number."|
| Task ID does not exist      | "✗ Error: Task #[ID] not found."                |
| Deletion cancelled          | "⚠ Deletion cancelled."                         |

**Example Interaction:**
```
Enter task ID to delete: 2

Task to delete:
[2] ✓ Complete specification
    Finished writing detailed requirements

Are you sure you want to delete this task? (y/n): y
✓ Task #2 deleted successfully!
```

**Cancel Example:**
```
Are you sure you want to delete this task? (y/n): n
⚠ Deletion cancelled.
```

---

### 3.5 Feature 5: Mark Task as Complete/Incomplete

**Description:** Toggle the completion status of a task by ID.

**User Flow:**
1. User selects "Mark Task Complete/Incomplete" from main menu
2. System prompts: "Enter task ID to toggle status: "
3. User enters task ID
4. System validates ID exists
5. System toggles completion status
6. System displays: "✓ Task #[ID] marked as [complete/incomplete]!"
7. System shows updated task
8. System returns to main menu

**Inputs:**
- `task_id` (integer, required): Must be valid existing task ID

**Toggle Logic:**
- If task.completed == False → set to True
- If task.completed == True → set to False

**Validation Rules:**
- Task ID MUST exist

**Error Handling:**
| Error Condition              | Error Message                                    |
|------------------------------|--------------------------------------------------|
| Invalid task ID (non-number)| "✗ Error: Invalid task ID. Please enter a number."|
| Task ID does not exist      | "✗ Error: Task #[ID] not found."                |

**Example Interaction (Mark Complete):**
```
Enter task ID to toggle status: 1
✓ Task #1 marked as complete!

[1] ✓ Write comprehensive README
    Document setup and usage instructions
```

**Example Interaction (Mark Incomplete):**
```
Enter task ID to toggle status: 1
✓ Task #1 marked as incomplete!

[1] ✗ Write comprehensive README
    Document setup and usage instructions
```

---

## 4. User Interface Design

### 4.1 Main Menu

**Display Format:**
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

**Menu Behavior:**
- Display menu after each operation completes
- Accept numerical input (0-5)
- Clear and redisplay menu after each action
- Menu runs in infinite loop until user selects "0. Exit"

**Input Validation:**
- Accept only integers 0-5
- Display error for invalid input: "✗ Invalid choice. Please enter 0-5."
- Re-prompt user after invalid input

### 4.2 Exit Behavior

**User Flow:**
1. User selects "0. Exit" from main menu
2. System displays: "Thank you for using Todo List Manager. Goodbye!"
3. Application terminates gracefully

---

## 5. Error Handling

### 5.1 Input Validation
All user inputs MUST be validated before processing:
- Type validation (integer where expected)
- Range validation (menu choices 0-5)
- Length validation (title/description character limits)
- Required field validation (title must not be empty)

### 5.2 Error Message Format
All error messages MUST follow this format:
```
✗ Error: [Clear description of the problem]
```

Warning messages MUST follow this format:
```
⚠ Warning: [Clear description of the warning]
```

Success messages MUST follow this format:
```
✓ [Action completed successfully]
```

### 5.3 Error Recovery
- After displaying an error, return to main menu
- Do NOT crash or exit the application on user input errors
- Provide clear guidance on how to correct the error

---

## 6. Non-Functional Requirements

### 6.1 Code Quality
- Follow PEP 8 style guidelines
- Use type hints for all function signatures
- Write docstrings for all functions and classes
- Keep functions under 20 lines where possible
- Use meaningful variable and function names

### 6.2 Performance
- Menu display: < 100ms
- Task operations (add/update/delete): < 50ms
- List display: < 200ms for up to 100 tasks

### 6.3 Usability
- Clear, concise prompts
- Consistent formatting throughout
- Immediate feedback for all actions
- Easy to navigate menu system
- Graceful handling of all errors

### 6.4 Maintainability
- Modular code structure
- Separation of concerns (UI, business logic, data storage)
- Easy to add new features
- Well-documented code

---

## 7. Technical Constraints

### 7.1 Python Version
- MUST use Python 3.13 or higher
- MUST use modern Python syntax and features

### 7.2 Dependencies
- Standard library ONLY
- NO external packages allowed
- NO database or file I/O libraries

### 7.3 Storage
- In-memory ONLY
- Data persists only during application runtime
- Data lost when application exits

---

## 8. Testing Requirements

### 8.1 Manual Testing Checklist
The following scenarios MUST be tested:

**Add Task:**
- [ ] Add task with title only
- [ ] Add task with title and description
- [ ] Attempt to add task with empty title
- [ ] Attempt to add task with title > 200 characters
- [ ] Attempt to add task with description > 1000 characters
- [ ] Verify ID auto-increments correctly

**View Tasks:**
- [ ] View empty task list
- [ ] View single task
- [ ] View multiple tasks (completed and incomplete)
- [ ] Verify status indicators display correctly
- [ ] Verify task count summary is accurate

**Update Task:**
- [ ] Update title only
- [ ] Update description only
- [ ] Update both title and description
- [ ] Keep current values (press Enter for both)
- [ ] Attempt to update non-existent task ID
- [ ] Attempt to set empty title

**Delete Task:**
- [ ] Delete existing task (confirm)
- [ ] Delete existing task (cancel)
- [ ] Attempt to delete non-existent task ID
- [ ] Verify task is removed from list

**Mark Complete/Incomplete:**
- [ ] Mark incomplete task as complete
- [ ] Mark complete task as incomplete
- [ ] Attempt to toggle non-existent task ID
- [ ] Verify status changes correctly

**Menu and Navigation:**
- [ ] Select each menu option (1-5, 0)
- [ ] Enter invalid menu choice (letter)
- [ ] Enter invalid menu choice (out of range number)
- [ ] Verify menu redisplays after each operation
- [ ] Exit application gracefully

---

## 9. Deliverables

### 9.1 Source Code
- `src/main.py` - Application entry point
- `src/todo_manager.py` - Core business logic
- `src/ui.py` - User interface functions
- Additional modules as needed per architecture plan

### 9.2 Documentation
- `README.md` - Setup and usage instructions
- `CLAUDE.md` - Claude Code development guidance
- `.specify/memory/constitution.md` - Project constitution
- `specs/001-requirements-spec.md` - This document
- `plans/001-architecture-plan.md` - Architecture and design plan
- `tasks/001-implementation-tasks.md` - Task breakdown with acceptance criteria

### 9.3 Process Documentation
- `history/prompts/` - All prompts and Claude Code interactions
- Iteration logs showing spec → plan → tasks → implement workflow

---

## 10. Acceptance Criteria

This specification is considered complete and approved when:

- [ ] All 5 features are fully specified with inputs, outputs, and error cases
- [ ] Task data model is clearly defined
- [ ] CLI menu design is detailed and unambiguous
- [ ] All error conditions are identified and messages defined
- [ ] Testing requirements are comprehensive
- [ ] User flows are described step-by-step
- [ ] Non-functional requirements are stated
- [ ] Technical constraints are documented
- [ ] User has reviewed and approved this specification

---

## 11. References

- **Constitution**: `.specify/memory/constitution.md`
- **Workflow**: Spec → Plan → Tasks → Implement (via Claude Code)
- **Python Style**: PEP 8 - Style Guide for Python Code
- **Type Hints**: PEP 484 - Type Hints

---

## 12. Approval

**Status**: ⏳ Awaiting User Approval

Once approved, proceed to Planning Phase to generate:
`plans/001-architecture-plan.md`

---

**End of Specification Document**
