# Testing Guide - Phase I Todo App

## Quick Start Testing

### Option 1: Interactive Manual Testing

1. **Run the application**:
   ```bash
   cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
   python src/main.py
   ```

2. **Follow the test scenarios below** and mark them off as you test.

---

## Test Scenarios

### Scenario 1: Basic Add & View Flow (5 minutes)

```
Step 1: View empty list
- Select option 2
- Expect: "No tasks found. Add your first task!"

Step 2: Add your first task
- Select option 1
- Title: "Buy groceries"
- Description: "Milk, eggs, bread"
- Expect: "✓ Task #1 added successfully!"

Step 3: View the task
- Select option 2
- Expect: Task displayed with ID [1], status ✗, title, and description

Step 4: Add more tasks
- Select option 1
- Title: "Complete homework"
- Description: "Math assignment chapter 5"
- Expect: "✓ Task #2 added successfully!"

- Select option 1
- Title: "Call dentist"
- Description: "" (press Enter to skip)
- Expect: "✓ Task #3 added successfully!"

Step 5: View all tasks
- Select option 2
- Expect: 3 tasks listed, all with ✗ status
- Summary: "Total: 3 tasks (0 completed, 3 pending)"
```

---

### Scenario 2: Mark Tasks Complete (3 minutes)

```
Step 1: Mark task #1 as complete
- Select option 5
- Enter task ID: 1
- Expect: "✓ Task #1 marked as complete!"
- Status shows ✓

Step 2: Mark task #2 as complete
- Select option 5
- Enter task ID: 2
- Expect: "✓ Task #2 marked as complete!"

Step 3: View all tasks
- Select option 2
- Expect: Tasks #1 and #2 show ✓, task #3 shows ✗
- Summary: "Total: 3 tasks (2 completed, 1 pending)"

Step 4: Toggle task #1 back to incomplete
- Select option 5
- Enter task ID: 1
- Expect: "✓ Task #1 marked as incomplete!"
- Status shows ✗
```

---

### Scenario 3: Update Tasks (4 minutes)

```
Step 1: Update task #3 title only
- Select option 3
- Enter task ID: 3
- View current task details
- New title: "Schedule dentist appointment"
- New description: (press Enter)
- Expect: "✓ Task #3 updated successfully!"
- Updated task shows new title

Step 2: Update task #2 description only
- Select option 3
- Enter task ID: 2
- New title: (press Enter)
- New description: "Algebra and geometry problems"
- Expect: "✓ Task #2 updated successfully!"

Step 3: Update both title and description
- Select option 3
- Enter task ID: 1
- New title: "Weekly grocery shopping"
- New description: "Milk, eggs, bread, butter, cheese"
- Expect: Both fields updated

Step 4: Try updating with no changes
- Select option 3
- Enter task ID: 1
- New title: (press Enter)
- New description: (press Enter)
- Expect: "⚠ Warning: No changes were made."
```

---

### Scenario 4: Delete Tasks (3 minutes)

```
Step 1: Delete with confirmation
- Select option 4
- Enter task ID: 2
- View task to be deleted
- Confirm: y
- Expect: "✓ Task #2 deleted successfully!"

Step 2: Verify deletion
- Select option 2
- Expect: Only tasks #1 and #3 shown (no task #2)

Step 3: Delete with cancellation
- Select option 4
- Enter task ID: 3
- Confirm: n
- Expect: "⚠ Deletion cancelled."

Step 4: Verify cancellation
- Select option 2
- Expect: Task #3 still exists
```

---

### Scenario 5: Error Handling (5 minutes)

```
Test 1: Empty title
- Select option 1
- Title: (press Enter or type spaces)
- Expect: "✗ Error: Task title cannot be empty."

Test 2: Title too long (201 characters)
- Select option 1
- Title: (paste 201 characters)
- Expect: "✗ Error: Title must be 200 characters or less."

Test 3: Description too long (1001 characters)
- Select option 1
- Title: "Test"
- Description: (paste 1001 characters)
- Expect: "✗ Error: Description must be 1000 characters or less."

Test 4: Update non-existent task
- Select option 3
- Enter task ID: 999
- Expect: "✗ Error: Task #999 not found."

Test 5: Delete non-existent task
- Select option 4
- Enter task ID: 999
- Expect: "✗ Error: Task #999 not found."

Test 6: Toggle non-existent task
- Select option 5
- Enter task ID: 999
- Expect: "✗ Error: Task #999 not found."

Test 7: Invalid menu choice (letter)
- Enter choice: abc
- Expect: "✗ Invalid choice. Please enter 0-5."
- Menu re-displayed

Test 8: Invalid menu choice (out of range)
- Enter choice: 9
- Expect: "✗ Invalid choice. Please enter 0-5."

Test 9: Update with empty title
- Select option 3
- Enter valid task ID
- New title: (spaces only)
- Expect: "✗ Error: Title cannot be empty."
```

---

### Scenario 6: ID Auto-increment (2 minutes)

```
Step 1: Create 3 tasks (IDs: 1, 2, 3)
- Add task 1
- Add task 2
- Add task 3

Step 2: Delete task #2
- Delete task ID: 2

Step 3: Add a new task
- Add task 4
- Expect: New task gets ID #4 (NOT #2)
- IDs are never reused ✓

Step 4: View all tasks
- Expect: Tasks with IDs 1, 3, 4 (no ID 2)
```

---

### Scenario 7: Exit Application (1 minute)

```
Step 1: Exit gracefully
- Select option 0
- Expect: "Thank you for using Todo List Manager. Goodbye!"
- Application terminates

Step 2: Restart and verify empty
- Run application again
- Select option 2
- Expect: "No tasks found" (data not persisted - in-memory only)
```

---

## Using the Manual Test Checklist

For comprehensive testing, use the detailed checklist:

```bash
# Open the test checklist
notepad tests/manual_test_checklist.md
```

The checklist contains **35 detailed test cases** covering:
- Add Task (6 tests)
- View Tasks (5 tests)
- Update Task (6 tests)
- Delete Task (4 tests)
- Mark Complete/Incomplete (4 tests)
- Menu and Navigation (5 tests)
- Integration Tests (3 tests)

Mark each test as PASS/FAIL as you execute them.

---

## Automated Testing with Script

Create a test input file for automated testing:

```bash
# Create test input file
cat > test_input.txt << 'EOF'
1
Task 1
Description 1
1
Task 2
Description 2
2
5
1
2
4
1
y
2
0
EOF

# Run with test input
python src/main.py < test_input.txt
```

---

## Tips for Testing

1. **Test in Order**: Follow scenarios 1-7 in sequence for logical flow
2. **Take Notes**: Write down any bugs or unexpected behavior
3. **Edge Cases**: Try extreme inputs (very long text, special characters)
4. **Multiple Sessions**: Test data isolation between sessions
5. **Performance**: Note any slowness with many tasks (try 50+ tasks)

---

## Expected Time

- **Quick Test** (Scenarios 1-4): 15 minutes
- **Full Test** (All scenarios): 30 minutes
- **Comprehensive** (Manual checklist): 45-60 minutes

---

## Reporting Issues

If you find any issues:

1. Note the scenario/test number
2. Record exact steps to reproduce
3. Capture error message if any
4. Note expected vs actual behavior

---

## Success Criteria

✅ All 7 scenarios pass without errors
✅ All error messages are user-friendly
✅ Application never crashes
✅ Data persists during session only
✅ Menu always redisplays after operations
✅ Exit is graceful with goodbye message

---

**Happy Testing! 🧪**
