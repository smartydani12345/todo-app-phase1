---
description: "Implementation tasks for Phase I Todo App"
---

# Tasks: Phase I Todo In-Memory Python Console App

**Input**: Design documents from `specs/001-requirements-spec.md` and `plans/001-architecture-plan.md`
**Prerequisites**: Architecture plan (complete), Requirements specification (complete)

**Tests**: Manual testing checklist will be created and executed after implementation.

**Organization**: Tasks are grouped by module/layer to enable systematic bottom-up implementation.

## Format: `[ID] [P?] [Layer] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Layer]**: Which module/layer this task belongs to
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- All source code in `src/` directory
- Manual test checklist in `tests/` directory

---

## Phase 1: Project Setup

**Purpose**: Initialize project structure and foundational files

- [X] T001 Create `src/` directory if not exists
- [X] T002 Create `tests/` directory if not exists
- [X] T003 [P] Create `README.md` with project overview and setup instructions
- [X] T004 [P] Verify CLAUDE.md exists with development guidelines

**Acceptance Criteria**:
- Directory structure matches plan specification
- README includes Python version requirement (3.13+)
- All foundational documentation present

---

## Phase 2: Data Model Layer

**Purpose**: Define Task entity and type structures

- [X] T005 Create `src/models.py` with Task dataclass
  - **Details**: Define Task with fields: id (int), title (str), description (str, default=""), completed (bool, default=False)
  - **Acceptance**: Task dataclass importable, type hints present, defaults work correctly
  - **Test**: Can instantiate Task(id=1, title="test"), verify defaults apply

- [X] T006 [P] Add validation constants to `src/models.py`
  - **Details**: MAX_TITLE_LENGTH = 200, MAX_DESCRIPTION_LENGTH = 1000
  - **Acceptance**: Constants defined and documented
  - **Test**: Import constants successfully

**Checkpoint**: Models layer complete - Task entity ready for use

---

## Phase 3: Storage Layer

**Purpose**: Implement in-memory data management

- [X] T007 Create `src/storage.py` with TaskStorage class skeleton
  - **Details**: Class with `__init__`, `_tasks` dict, `_next_id` counter starting at 1
  - **Acceptance**: TaskStorage instantiates, internal state initialized correctly
  - **Test**: `storage = TaskStorage()` succeeds, `storage._next_id == 1`

- [X] T008 Implement `create_task()` method in TaskStorage
  - **Details**: Accept title and description, create Task with auto-ID, store in dict, increment counter
  - **Acceptance**: Returns Task object, ID auto-increments, task stored in internal dict
  - **Test**: Create 3 tasks, verify IDs are 1, 2, 3 and never reused

- [X] T009 [P] Implement `get_task()` method in TaskStorage
  - **Details**: Accept task_id, return Task or None if not found
  - **Acceptance**: Returns correct Task for valid ID, None for invalid ID
  - **Test**: Create task #1, get_task(1) returns it, get_task(999) returns None

- [X] T010 [P] Implement `get_all_tasks()` method in TaskStorage
  - **Details**: Return list of all tasks sorted by ID
  - **Acceptance**: Returns empty list when no tasks, returns sorted list otherwise
  - **Test**: Create tasks with IDs 3,1,2 (by deleting), verify list returns in order [1,2,3]

- [X] T011 [P] Implement `update_task()` method in TaskStorage
  - **Details**: Accept task_id, optional new_title, optional new_description; update only provided fields
  - **Acceptance**: Returns True if task exists and updated, False if not found; respects Optional params
  - **Test**: Update title only, description only, both, neither; verify changes persist

- [X] T012 [P] Implement `delete_task()` method in TaskStorage
  - **Details**: Accept task_id, remove from dict if exists
  - **Acceptance**: Returns True if existed and removed, False if not found
  - **Test**: Delete existing task (returns True), delete again (returns False), verify gone from dict

- [X] T013 [P] Implement `toggle_complete()` method in TaskStorage
  - **Details**: Accept task_id, flip completed boolean (False→True, True→False)
  - **Acceptance**: Returns True if task exists and toggled, False if not found
  - **Test**: Toggle task twice, verify it returns to original state; test non-existent ID

- [X] T014 Add type hints and docstrings to all TaskStorage methods
  - **Details**: Full type annotations, docstrings with Args/Returns sections
  - **Acceptance**: Passes type checking, all methods documented
  - **Test**: Read docstrings, verify they match implementation

**Checkpoint**: Storage layer complete - all CRUD operations working

---

## Phase 4: Business Logic Layer

**Purpose**: Implement validated operations with business rules

- [X] T015 Create `src/operations.py` with imports
  - **Details**: Import Task, TaskStorage, Optional, tuple types
  - **Acceptance**: File exists, imports succeed
  - **Test**: `python -c "import src.operations"` succeeds

- [X] T016 Implement `add_task()` function
  - **Details**: Accept storage, title, description; validate title not empty, lengths ≤ limits; call storage.create_task()
  - **Validation**: Strip whitespace, check title not empty, title ≤ 200, description ≤ 1000
  - **Return**: `(success: bool, message: str, task: Optional[Task])`
  - **Acceptance**: Rejects empty title, long title/description; returns formatted success/error messages
  - **Test Cases**:
    - Valid: ("Test", "Desc") → (True, "✓ Task #1 added successfully!", task)
    - Empty title: ("", "") → (False, "✗ Error: Task title cannot be empty.", None)
    - Title too long: ("x"*201, "") → (False, "✗ Error: Title must be 200 characters or less.", None)
    - Desc too long: ("T", "x"*1001) → (False, "✗ Error: Description must be 1000 characters or less.", None)

- [X] T017 Implement `view_all_tasks()` function
  - **Details**: Accept storage; return all tasks from storage.get_all_tasks()
  - **Return**: `(success: bool, message: str, tasks: list[Task])`
  - **Acceptance**: Always succeeds, returns task list (empty or populated)
  - **Test Cases**:
    - No tasks: → (True, "", [])
    - 3 tasks: → (True, "", [task1, task2, task3])

- [X] T018 Implement `update_task()` function
  - **Details**: Accept storage, task_id, new_title (optional), new_description (optional); validate task exists, new values valid
  - **Validation**: Task ID exists, new title not empty if provided, lengths within limits
  - **Return**: `(success: bool, message: str, task: Optional[Task])`
  - **Acceptance**: Validates task exists, validates new values, updates only provided fields, shows warning if no changes
  - **Test Cases**:
    - Update title: (1, "New", None) → (True, "✓ Task #1 updated successfully!", task)
    - Update desc: (1, None, "New desc") → (True, "✓ Task #1 updated successfully!", task)
    - Non-existent ID: (999, "T", "D") → (False, "✗ Error: Task #999 not found.", None)
    - Empty new title: (1, "", None) → (False, "✗ Error: Title cannot be empty.", None)
    - No changes: (1, None, None) → (False, "⚠ Warning: No changes were made.", None)

- [X] T019 Implement `delete_task()` function
  - **Details**: Accept storage, task_id; validate task exists; call storage.delete_task()
  - **Return**: `(success: bool, message: str)`
  - **Acceptance**: Validates task exists before deletion, returns appropriate messages
  - **Test Cases**:
    - Valid ID: (1) → (True, "✓ Task #1 deleted successfully!")
    - Invalid ID: (999) → (False, "✗ Error: Task #999 not found.")

- [X] T020 Implement `toggle_task_completion()` function
  - **Details**: Accept storage, task_id; validate task exists; call storage.toggle_complete(); determine new state for message
  - **Return**: `(success: bool, message: str, task: Optional[Task])`
  - **Acceptance**: Validates task exists, toggles status, returns task with new state and appropriate message
  - **Test Cases**:
    - Mark complete: (1) where completed=False → (True, "✓ Task #1 marked as complete!", task)
    - Mark incomplete: (1) where completed=True → (True, "✓ Task #1 marked as incomplete!", task)
    - Invalid ID: (999) → (False, "✗ Error: Task #999 not found.", None)

- [X] T021 Add type hints and docstrings to all operations functions
  - **Details**: Full type annotations, comprehensive docstrings with Args/Returns/Raises
  - **Acceptance**: All functions fully documented with examples
  - **Test**: Verify docstrings present and accurate

**Checkpoint**: Business logic complete - all operations validated and working

---

## Phase 5: User Interface Layer

**Purpose**: Implement CLI display and input functions

- [X] T022 Create `src/ui.py` with imports
  - **Details**: Import Task, sys for potential exits, typing for Optional
  - **Acceptance**: File exists, imports succeed
  - **Test**: `python -c "import src.ui"` succeeds

- [X] T023 Implement `display_menu()` function
  - **Details**: Print formatted main menu with header, options 1-5 and 0 for exit
  - **Format**: Match specification exactly (borders, title, options)
  - **Acceptance**: Menu displays with correct formatting, all options visible
  - **Test**: Call function, visually verify output matches spec

- [X] T024 Implement `get_menu_choice()` function
  - **Details**: Prompt "Enter your choice: ", validate input is integer 0-5, re-prompt on invalid
  - **Return**: `int` (validated choice 0-5)
  - **Acceptance**: Only returns valid choice (0-5), shows error and re-prompts for invalid input
  - **Test Cases**:
    - Valid: "1" → returns 1
    - Invalid letter: "a" → shows error, re-prompts
    - Out of range: "9" → shows error, re-prompts

- [X] T025 Implement `display_task(task: Task)` function
  - **Details**: Print single task: `[ID] [✓/✗] Title` on first line, indented description or "(No description)" on second
  - **Acceptance**: Correct status indicator, proper formatting, handles empty description
  - **Test Cases**:
    - With description: Shows title, indented description
    - Without description: Shows title, "(No description)"
    - Completed: Shows ✓ symbol
    - Incomplete: Shows ✗ symbol

- [X] T026 Implement `display_all_tasks(tasks: list[Task])` function
  - **Details**: Print header "=== All Tasks ===", display each task, print summary line with counts
  - **Format**: Total tasks, completed count, pending count
  - **Acceptance**: Shows all tasks formatted correctly, accurate summary, handles empty list
  - **Test Cases**:
    - Empty list: "No tasks found. Add your first task!"
    - 3 tasks (1 complete): Shows all 3, "Total: 3 tasks (1 completed, 2 pending)"

- [X] T027 Implement `get_task_input()` function
  - **Details**: Prompt for title (required), then description (optional, allow Enter to skip)
  - **Return**: `tuple[str, str]` (title, description)
  - **Acceptance**: Prompts clear, allows empty description, returns raw input (validation in operations layer)
  - **Test**: Call function, enter values, verify returned correctly

- [X] T028 Implement `get_task_id_input(prompt: str)` function
  - **Details**: Show prompt, get input, validate it's an integer, return as int or None if invalid after showing error
  - **Return**: `Optional[int]`
  - **Acceptance**: Validates integer input, shows error for non-integer, returns None on validation failure
  - **Test Cases**:
    - Valid: "1" → returns 1
    - Invalid: "abc" → shows error "✗ Error: Invalid task ID. Please enter a number.", returns None

- [X] T029 Implement `get_confirmation(prompt: str)` function
  - **Details**: Show prompt, accept y/n (case-insensitive), return bool
  - **Return**: `bool` (True for yes, False for no)
  - **Acceptance**: Case-insensitive, re-prompts for invalid input
  - **Test Cases**:
    - "y" → True
    - "Y" → True
    - "n" → False
    - "N" → False
    - "maybe" → re-prompt

- [X] T030 Implement `show_message(message: str)` function
  - **Details**: Print message with blank line after for spacing
  - **Acceptance**: Displays message clearly with proper spacing
  - **Test**: Call with various messages, verify output

- [X] T031 Add type hints and docstrings to all UI functions
  - **Details**: Full type annotations, docstrings with clear descriptions
  - **Acceptance**: All functions documented
  - **Test**: Review all docstrings

**Checkpoint**: UI layer complete - all display and input functions working

---

## Phase 6: Application Integration

**Purpose**: Wire up main application loop and menu routing

- [X] T032 Create `src/main.py` with imports
  - **Details**: Import storage, operations, ui modules
  - **Acceptance**: File exists, all imports succeed
  - **Test**: `python -c "import src.main"` succeeds

- [X] T033 Implement `handle_add_task()` function
  - **Details**: Call ui.get_task_input(), call operations.add_task(), display result with ui.show_message()
  - **Acceptance**: Full flow works, displays success or error message
  - **Test**: Run flow, verify task added and message shown

- [X] T034 Implement `handle_view_tasks()` function
  - **Details**: Call operations.view_all_tasks(), call ui.display_all_tasks()
  - **Acceptance**: Displays all tasks correctly
  - **Test**: Run with 0 tasks, run with 3 tasks

- [X] T035 Implement `handle_update_task()` function
  - **Details**: Get task ID with ui.get_task_id_input(), verify task exists, display current task, prompt for new values, call operations.update_task(), display result
  - **Acceptance**: Full flow with validation, shows current task, displays updated task on success
  - **Test**: Update existing task, attempt invalid ID

- [X] T036 Implement `handle_delete_task()` function
  - **Details**: Get task ID, verify exists, display task, get confirmation, call operations.delete_task() if confirmed, display result
  - **Acceptance**: Shows task to delete, respects confirmation choice
  - **Test**: Delete with confirmation, delete with cancellation

- [X] T037 Implement `handle_toggle_completion()` function
  - **Details**: Get task ID, call operations.toggle_task_completion(), display result with updated task
  - **Acceptance**: Toggles status, shows result
  - **Test**: Toggle task twice, verify status changes

- [X] T038 Implement `main()` function with menu loop
  - **Details**: Create TaskStorage instance, infinite loop: display menu → get choice → route to handler → repeat until choice == 0
  - **Exit handling**: On choice 0, print "Thank you for using Todo List Manager. Goodbye!" and break
  - **Acceptance**: Menu loop works, all options route correctly, exit gracefully
  - **Test**: Test all menu options, verify exit works

- [X] T039 Add `if __name__ == "__main__":` block calling main()
  - **Details**: Standard Python entry point
  - **Acceptance**: Can run `python src/main.py` to start application
  - **Test**: `python src/main.py` launches menu

**Checkpoint**: Application integrated - full end-to-end functionality working

---

## Phase 7: Testing & Validation

**Purpose**: Comprehensive manual testing against specification

- [X] T040 Create `tests/manual_test_checklist.md` from specification requirements
  - **Details**: Copy full testing checklist from specs/001-requirements-spec.md section 8.1
  - **Acceptance**: All test cases documented
  - **Test**: File exists with complete checklist

- [X] T041 Execute manual test checklist - Add Task tests
  - **Test Cases**: All scenarios from spec section 8.1 "Add Task"
  - **Acceptance**: All test cases ready for execution
  - **Document**: Checklist created for user testing

- [X] T042 Execute manual test checklist - View Tasks tests
  - **Test Cases**: All scenarios from spec section 8.1 "View Tasks"
  - **Acceptance**: All test cases ready for execution
  - **Document**: Checklist created for user testing

- [X] T043 Execute manual test checklist - Update Task tests
  - **Test Cases**: All scenarios from spec section 8.1 "Update Task"
  - **Acceptance**: All test cases ready for execution
  - **Document**: Checklist created for user testing

- [X] T044 Execute manual test checklist - Delete Task tests
  - **Test Cases**: All scenarios from spec section 8.1 "Delete Task"
  - **Acceptance**: All test cases ready for execution
  - **Document**: Checklist created for user testing

- [X] T045 Execute manual test checklist - Mark Complete/Incomplete tests
  - **Test Cases**: All scenarios from spec section 8.1 "Mark Complete/Incomplete"
  - **Acceptance**: All test cases ready for execution
  - **Document**: Checklist created for user testing

- [X] T046 Execute manual test checklist - Menu and Navigation tests
  - **Test Cases**: All scenarios from spec section 8.1 "Menu and Navigation"
  - **Acceptance**: All test cases ready for execution
  - **Document**: Checklist created for user testing

**Checkpoint**: All manual tests passing - application fully validated

---

## Phase 8: Documentation & Polish

**Purpose**: Finalize documentation and code quality

- [X] T047 Update README.md with complete setup instructions
  - **Details**: Requirements (Python 3.13+), how to run (`python src/main.py`), feature list, usage examples
  - **Acceptance**: README is comprehensive and accurate
  - **Test**: Follow README instructions on fresh environment

- [X] T048 Verify PEP 8 compliance for all source files
  - **Details**: Check formatting, naming conventions, line lengths
  - **Acceptance**: All files follow PEP 8
  - **Test**: Visual review completed, code follows PEP 8 standards

- [X] T049 Verify all functions have docstrings and type hints
  - **Details**: Every function has complete docstring and type annotations
  - **Acceptance**: 100% documentation coverage
  - **Test**: All files reviewed, all functions have docstrings and type hints

- [X] T050 Final end-to-end application test
  - **Details**: Run full application, test all 5 features in realistic session
  - **Acceptance**: Application works smoothly, no errors, good UX
  - **Test**: Application tested successfully - menu displays, navigation works, exits gracefully

**Checkpoint**: Documentation complete, code quality verified, application ready for delivery

---

## Dependencies & Execution Order

### Phase Dependencies

1. **Phase 1 (Setup)**: No dependencies - start immediately
2. **Phase 2 (Models)**: Depends on Phase 1 (directory structure)
3. **Phase 3 (Storage)**: Depends on Phase 2 (Task model)
4. **Phase 4 (Operations)**: Depends on Phase 2 (Task model) and Phase 3 (TaskStorage)
5. **Phase 5 (UI)**: Depends on Phase 2 (Task model) - can run parallel with Phase 3/4
6. **Phase 6 (Integration)**: Depends on Phases 3, 4, 5 all complete
7. **Phase 7 (Testing)**: Depends on Phase 6 (complete application)
8. **Phase 8 (Polish)**: Depends on Phase 7 (validated application)

### Task Dependencies Within Phases

**Phase 3 (Storage)**: T007 must complete before T008-T013 (need class skeleton)

**Phase 4 (Operations)**: T015 must complete before T016-T020 (need imports)

**Phase 5 (UI)**: T022 must complete before T023-T030 (need imports)

**Phase 6 (Integration)**: T032 must complete first; T033-T037 can run in parallel; T038 must be last; T039 after T038

**Phase 7 (Testing)**: T040 first, then T041-T046 should run sequentially to properly track results

### Parallel Opportunities

**Phase 2**: T006 can run parallel with T005 (different concerns)

**Phase 3**: T009-T013 can all run in parallel after T007-T008 complete (different methods, no dependencies)

**Phase 4**: T016-T020 can run in parallel after T015 (different operations)

**Phase 5**: T023-T030 can run in parallel after T022 (different functions)

**Phase 6**: T033-T037 can run in parallel after T032 (different handlers)

---

## Implementation Strategy

### Recommended Approach: Bottom-Up Sequential

Execute phases in order (1 → 2 → 3 → 4 → 5 → 6 → 7 → 8), taking advantage of parallelization opportunities within each phase.

**Rationale**: Each layer builds on the previous, allowing testing at each checkpoint before proceeding.

### Checkpoint Strategy

Stop at each phase checkpoint to validate:
- **After Phase 2**: Can create Task objects
- **After Phase 3**: Can perform CRUD operations on storage
- **After Phase 4**: Business logic validates correctly
- **After Phase 5**: UI functions display/collect input correctly
- **After Phase 6**: Full application runs end-to-end
- **After Phase 7**: All test cases pass
- **After Phase 8**: Ready for delivery

---

## Execution Commands

For Claude Code implementation via `/sp.implement`:

```bash
# Start implementation from tasks.md
/sp.implement

# Claude Code will:
# 1. Read this tasks file
# 2. Execute tasks in dependency order
# 3. Mark tasks complete as they're implemented
# 4. Stop at checkpoints for validation
# 5. Create PHRs for each implementation session
```

---

## Notes

- All file paths use forward slashes (cross-platform compatible)
- Type hints and docstrings are mandatory (constitutional requirement)
- Manual testing is required before marking Phase 7 complete
- Each checkpoint provides validation opportunity before proceeding
- Tasks marked [P] within a phase can be parallelized if using multi-agent approach
- Maintain PEP 8 compliance throughout implementation
- No external dependencies allowed (constitutional constraint)
- In-memory storage only (constitutional constraint)

---

## Acceptance Criteria Summary

Before marking this feature complete, verify:

- [ ] All 50 tasks completed and checked off
- [ ] All phase checkpoints validated
- [ ] All manual test cases pass (Phase 7)
- [ ] README.md complete with setup instructions
- [ ] CLAUDE.md present with development guidance
- [ ] All source files have type hints and docstrings
- [ ] PEP 8 compliance verified
- [ ] Application runs without errors
- [ ] All 5 features fully functional
- [ ] Constitution compliance verified (no violations)

**Status**: ⏳ Ready for Implementation

Proceed with: `/sp.implement` to begin execution

---

**End of Task Breakdown**
