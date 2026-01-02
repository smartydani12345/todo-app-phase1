# Manual Testing Checklist - Phase I Todo App

**Version**: 1.0.0
**Date**: 2026-01-02
**Application**: Todo In-Memory Python Console App

---

## Test Execution Instructions

1. Run the application: `python src/main.py`
2. Execute each test scenario below in order
3. Mark each item as complete [X] when tested and passed
4. Note any issues or failures in the "Issues Found" section
5. All tests must pass before marking implementation complete

---

## 1. Add Task Tests

**Purpose**: Verify task creation with validation

- [ ] **AT-001**: Add task with title only
  - Input: Title = "Test task", Description = (press Enter)
  - Expected: Task created with ID 1, no description shown
  - Result: PASS / FAIL

- [ ] **AT-002**: Add task with title and description
  - Input: Title = "Buy groceries", Description = "Milk, eggs, bread"
  - Expected: Task created with both fields populated
  - Result: PASS / FAIL

- [ ] **AT-003**: Attempt to add task with empty title
  - Input: Title = "" (empty or spaces only), Description = "Test"
  - Expected: Error "✗ Error: Task title cannot be empty."
  - Result: PASS / FAIL

- [ ] **AT-004**: Attempt to add task with title > 200 characters
  - Input: Title = (201+ characters), Description = ""
  - Expected: Error "✗ Error: Title must be 200 characters or less."
  - Result: PASS / FAIL

- [ ] **AT-005**: Attempt to add task with description > 1000 characters
  - Input: Title = "Test", Description = (1001+ characters)
  - Expected: Error "✗ Error: Description must be 1000 characters or less."
  - Result: PASS / FAIL

- [ ] **AT-006**: Verify ID auto-increments correctly
  - Action: Add 3 tasks consecutively
  - Expected: Task IDs are 1, 2, 3 in sequence
  - Result: PASS / FAIL

---

## 2. View Tasks Tests

**Purpose**: Verify task display and formatting

- [ ] **VT-001**: View empty task list
  - Precondition: No tasks in system
  - Action: Select option 2
  - Expected: "No tasks found. Add your first task!"
  - Result: PASS / FAIL

- [ ] **VT-002**: View single task
  - Precondition: 1 task exists
  - Action: Select option 2
  - Expected: Task displayed with ID, status, title, description
  - Result: PASS / FAIL

- [ ] **VT-003**: View multiple tasks (completed and incomplete)
  - Precondition: 3+ tasks, mix of completed/incomplete
  - Action: Select option 2
  - Expected: All tasks displayed, status indicators (✓/✗) correct
  - Result: PASS / FAIL

- [ ] **VT-004**: Verify status indicators display correctly
  - Action: Check ✓ for completed, ✗ for incomplete
  - Expected: Symbols match task status
  - Result: PASS / FAIL

- [ ] **VT-005**: Verify task count summary is accurate
  - Precondition: 5 tasks (2 completed, 3 pending)
  - Action: Select option 2
  - Expected: "Total: 5 tasks (2 completed, 3 pending)"
  - Result: PASS / FAIL

---

## 3. Update Task Tests

**Purpose**: Verify task modification with validation

- [ ] **UT-001**: Update title only
  - Precondition: Task #1 exists
  - Input: New title = "Updated title", New description = (press Enter)
  - Expected: Title updated, description unchanged, success message
  - Result: PASS / FAIL

- [ ] **UT-002**: Update description only
  - Precondition: Task #1 exists
  - Input: New title = (press Enter), New description = "New description"
  - Expected: Description updated, title unchanged, success message
  - Result: PASS / FAIL

- [ ] **UT-003**: Update both title and description
  - Precondition: Task #1 exists
  - Input: New title = "Both updated", New description = "New desc"
  - Expected: Both fields updated, success message
  - Result: PASS / FAIL

- [ ] **UT-004**: Keep current values (press Enter for both)
  - Precondition: Task #1 exists
  - Input: New title = (press Enter), New description = (press Enter)
  - Expected: Warning "⚠ Warning: No changes were made."
  - Result: PASS / FAIL

- [ ] **UT-005**: Attempt to update non-existent task ID
  - Input: Task ID = 999
  - Expected: Error "✗ Error: Task #999 not found."
  - Result: PASS / FAIL

- [ ] **UT-006**: Attempt to set empty title
  - Precondition: Task #1 exists
  - Input: New title = "" (empty or spaces), New description = "Test"
  - Expected: Error "✗ Error: Title cannot be empty."
  - Result: PASS / FAIL

---

## 4. Delete Task Tests

**Purpose**: Verify task deletion with confirmation

- [ ] **DT-001**: Delete existing task (confirm)
  - Precondition: Task #1 exists
  - Input: Task ID = 1, Confirmation = "y"
  - Expected: Task deleted, success message, task not in list
  - Result: PASS / FAIL

- [ ] **DT-002**: Delete existing task (cancel)
  - Precondition: Task #2 exists
  - Input: Task ID = 2, Confirmation = "n"
  - Expected: Warning "⚠ Deletion cancelled.", task still in list
  - Result: PASS / FAIL

- [ ] **DT-003**: Attempt to delete non-existent task ID
  - Input: Task ID = 999
  - Expected: Error "✗ Error: Task #999 not found."
  - Result: PASS / FAIL

- [ ] **DT-004**: Verify task is removed from list
  - Precondition: Delete task #1 (confirmed)
  - Action: View all tasks
  - Expected: Task #1 not displayed, other tasks remain
  - Result: PASS / FAIL

---

## 5. Mark Complete/Incomplete Tests

**Purpose**: Verify completion status toggling

- [ ] **MC-001**: Mark incomplete task as complete
  - Precondition: Task #1 exists with completed=False
  - Input: Task ID = 1
  - Expected: Message "✓ Task #1 marked as complete!", status shows ✓
  - Result: PASS / FAIL

- [ ] **MC-002**: Mark complete task as incomplete
  - Precondition: Task #1 is complete
  - Input: Task ID = 1
  - Expected: Message "✓ Task #1 marked as incomplete!", status shows ✗
  - Result: PASS / FAIL

- [ ] **MC-003**: Attempt to toggle non-existent task ID
  - Input: Task ID = 999
  - Expected: Error "✗ Error: Task #999 not found."
  - Result: PASS / FAIL

- [ ] **MC-004**: Verify status changes correctly
  - Action: Toggle task #1 twice
  - Expected: Status returns to original state after two toggles
  - Result: PASS / FAIL

---

## 6. Menu and Navigation Tests

**Purpose**: Verify menu system and error handling

- [ ] **MN-001**: Select each menu option (1-5, 0)
  - Action: Select options 1, 2, 3, 4, 5, 0 in sequence
  - Expected: Each option executes corresponding function
  - Result: PASS / FAIL

- [ ] **MN-002**: Enter invalid menu choice (letter)
  - Input: Menu choice = "a"
  - Expected: Error "✗ Invalid choice. Please enter 0-5.", re-prompt
  - Result: PASS / FAIL

- [ ] **MN-003**: Enter invalid menu choice (out of range number)
  - Input: Menu choice = 9
  - Expected: Error "✗ Invalid choice. Please enter 0-5.", re-prompt
  - Result: PASS / FAIL

- [ ] **MN-004**: Verify menu redisplays after each operation
  - Action: Add task, verify menu shown again
  - Expected: Menu displayed after every operation completes
  - Result: PASS / FAIL

- [ ] **MN-005**: Exit application gracefully
  - Input: Menu choice = 0
  - Expected: Message "Thank you for using Todo List Manager. Goodbye!", app exits
  - Result: PASS / FAIL

---

## 7. Integration Tests

**Purpose**: End-to-end workflow scenarios

- [ ] **IT-001**: Full workflow - Add, View, Update, Delete
  - Actions:
    1. Add 3 tasks
    2. View all tasks
    3. Update task #2
    4. Delete task #1
    5. View all tasks
  - Expected: All operations succeed, final list shows tasks #2 (updated) and #3 only
  - Result: PASS / FAIL

- [ ] **IT-002**: Task ID persistence after deletion
  - Actions:
    1. Add tasks #1, #2, #3
    2. Delete task #2
    3. Add new task
  - Expected: New task gets ID #4 (IDs never reused)
  - Result: PASS / FAIL

- [ ] **IT-003**: Empty to populated list flow
  - Actions:
    1. Start with empty list, view tasks
    2. Add first task
    3. View tasks
  - Expected: Empty message first, then task displayed after addition
  - Result: PASS / FAIL

---

## Test Summary

**Total Test Cases**: 35
**Passed**: ___
**Failed**: ___
**Skipped**: ___

**Overall Status**: PASS / FAIL

---

## Issues Found

| Test ID | Issue Description | Severity | Status |
|---------|------------------|----------|--------|
| | | | |
| | | | |
| | | | |

---

## Notes

- All tests executed on: [DATE]
- Python version: [VERSION]
- Operating System: [OS]
- Tester: [NAME]

---

## Sign-off

- [ ] All test cases passed
- [ ] No critical or high severity issues
- [ ] Application ready for delivery

**Tested By**: ___________________
**Date**: ___________________
**Signature**: ___________________
