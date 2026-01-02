# Testing Commands Reference

## 🚀 Basic Testing Commands

### **1. Run the App Interactively**
```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py
```

### **2. Run with UV (Recommended)**
```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
C:/Users/DELL/.local/bin/uv.exe run python src/main.py
```

### **3. Run with Activated Virtual Environment**
```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
.venv\Scripts\Activate.ps1
python src/main.py
```

---

## 🧪 Automated Test Scripts

### **Test 1: Quick Feature Test (30 seconds)**

Add 3 tasks, view them, mark 1 complete, and exit:

```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py <<EOF
1
Task 1
Description 1
1
Task 2
Description 2
1
Task 3
Description 3
2
5
1
2
0
EOF
```

### **Test 2: Full Feature Test (1 minute)**

Test all 5 features:

```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py <<EOF
1
Buy groceries
Milk, eggs, bread
1
Complete homework
Math assignment
2
5
1
3
2
Updated homework task

2
4
2
y
2
0
EOF
```

### **Test 3: Error Handling Test**

Test empty title and invalid IDs:

```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py <<EOF
1

Invalid title
1
Valid title

2
3
999

4
999

5
999

0
EOF
```

### **Test 4: ID Auto-increment Test**

Verify IDs are never reused:

```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py <<EOF
1
Task 1

1
Task 2

1
Task 3

2
4
2
y
1
Task 4

2
0
EOF
```

### **Test 5: Empty State Test**

View empty list:

```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py <<EOF
2
0
EOF
```

### **Test 6: Toggle Complete/Incomplete**

Test status toggling:

```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py <<EOF
1
Test task

5
1
5
1
2
0
EOF
```

### **Test 7: Update No Changes Warning**

Try updating without changes:

```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py <<EOF
1
Original task
Original description
3
1


2
0
EOF
```

### **Test 8: Delete Cancellation**

Test delete with cancel:

```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py <<EOF
1
Task to cancel delete

4
1
n
2
0
EOF
```

---

## 📊 Comprehensive Test Suite

Run all tests in sequence:

```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"

# Test 1: Add tasks
python src/main.py <<EOF
1
Task 1
Desc 1
1
Task 2
Desc 2
1
Task 3
Desc 3
2
0
EOF

# Test 2: Toggle completion
python src/main.py <<EOF
1
Complete me

5
1
2
0
EOF

# Test 3: Update task
python src/main.py <<EOF
1
Update me

3
1
Updated title
Updated description
2
0
EOF

# Test 4: Delete task
python src/main.py <<EOF
1
Delete me

4
1
y
2
0
EOF

# Test 5: Error handling
python src/main.py <<EOF
1


3
999

4
999

5
999

0
EOF
```

---

## 🎯 Testing Scenarios (Copy & Paste)

### **Scenario 1: Basic Workflow**
```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py
# Then manually:
# 1 → Add "Buy milk" / "From store"
# 2 → View tasks
# 5 → Toggle task 1
# 0 → Exit
```

### **Scenario 2: Error Testing**
```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py
# Then manually:
# 1 → Press Enter (empty title) - should error
# 3 → Enter ID 999 - should error
# 0 → Exit
```

### **Scenario 3: Full CRUD**
```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py
# Then manually:
# 1 → Add task
# 2 → View tasks
# 3 → Update task
# 4 → Delete task
# 0 → Exit
```

---

## 🔄 Loop Testing (Stress Test)

Create a test file with many operations:

```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"

# Create test input file
cat > test_input.txt << 'TESTEOF'
1
Task 1
Description 1
1
Task 2
Description 2
1
Task 3
Description 3
1
Task 4
Description 4
1
Task 5
Description 5
2
5
1
5
2
5
3
5
4
5
5
2
0
TESTEOF

# Run with test file
python src/main.py < test_input.txt
```

---

## 📝 Manual Testing Checklist

Follow the comprehensive test checklist:

```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
notepad tests/manual_test_checklist.md

# Then run app and test each item:
python src/main.py
```

---

## 🎓 Testing Guide

Open the full testing guide:

```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
notepad TESTING_GUIDE.md
```

Then run the app:
```bash
python src/main.py
```

---

## 🐛 Edge Case Tests

### **Test Long Title (200 chars)**
```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py <<EOF
1
$(python -c "print('x' * 200)")
Valid 200 char title
1
$(python -c "print('x' * 201)")
Should error
0
EOF
```

### **Test Long Description (1000 chars)**
```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py <<EOF
1
Valid task
$(python -c "print('x' * 1000)")
1
Valid task 2
$(python -c "print('x' * 1001)")
0
EOF
```

### **Test Special Characters**
```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py <<EOF
1
Task with émojis 🎉 and spëcial çhars!
Description with @#$%^&*()
2
0
EOF
```

---

## ⚡ Quick Commands

### **One-Line Test**
```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I" && python src/main.py
```

### **With UV One-Line**
```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I" && C:/Users/DELL/.local/bin/uv.exe run python src/main.py
```

### **Open Guide & Run**
```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I" && start notepad TESTING_GUIDE.md && python src/main.py
```

---

## 🎬 Demo Commands (For Presentation)

### **Demo 1: Quick Add & View**
```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py <<EOF
1
Prepare demo
Show all features
1
Practice presentation
Run through test scenarios
2
0
EOF
```

### **Demo 2: Complete Workflow**
```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py <<EOF
1
Phase I: Specification
Write detailed requirements
1
Phase II: Planning
Design architecture
1
Phase III: Implementation
Build application
2
5
1
5
2
5
3
2
0
EOF
```

---

## 📊 Test Summary

| Test Type | Command | Duration |
|-----------|---------|----------|
| Interactive | `python src/main.py` | Manual |
| Quick Test | Test 1 script | 30 sec |
| Full Feature | Test 2 script | 1 min |
| Error Test | Test 3 script | 30 sec |
| Comprehensive | All 8 tests | 5 min |
| Manual Checklist | Follow guide | 45 min |

---

## 💡 Tips

1. **Copy-paste** any test script directly into your terminal
2. **Modify** test data to suit your needs
3. **Combine** multiple tests for comprehensive validation
4. **Use** manual testing for exploratory testing
5. **Follow** TESTING_GUIDE.md for systematic testing

---

**Ready to test? Choose a command above and run it!** 🚀
