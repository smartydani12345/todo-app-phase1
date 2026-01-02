# PowerShell Commands for Todo App

## 🚀 **Copy-Paste These Commands in PowerShell**

You are here: `C:\Users\DELL\Desktop\Hackathone II Phase I`

---

## ✅ **Correct Commands**

### **Method 1: Direct Python (Easiest)**
```powershell
python src/main.py
```

### **Method 2: Using UV**
```powershell
uv run python src/main.py
```

### **Method 3: Full UV Path (If 'uv' not in PATH)**
```powershell
C:/Users/DELL/.local/bin/uv.exe run python src/main.py
```

---

## ❌ **Wrong Command (What You Tried)**

```powershell
# This is WRONG - missing 'python' and 'src/'
uv run main.py  # ❌ Error!

# This is CORRECT
uv run python src/main.py  # ✅ Works!
```

---

## 🎯 **Quick Tests - Copy & Paste**

### **Test 1: Add Task and View**
```powershell
python src/main.py
```
Then in the app:
- Press `1` → Enter "My task" → Enter "My description"
- Press `2` → View the task
- Press `0` → Exit

---

### **Test 2: Automated Quick Test**
```powershell
@"
1
Quick test task
Testing from PowerShell
2
0
"@ | python src/main.py
```

---

### **Test 3: Full Feature Test**
```powershell
@"
1
Buy groceries
Milk, eggs, bread
1
Complete homework
Math assignment
2
5
1
2
0
"@ | python src/main.py
```

---

### **Test 4: All Features Demo**
```powershell
@"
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
5
2
3
2
Updated Task 2

2
4
3
y
2
0
"@ | python src/main.py
```

---

## 📂 **File Operations**

### **View README**
```powershell
notepad README.md
```

### **View Testing Guide**
```powershell
notepad TESTING_GUIDE.md
```

### **View Test Commands**
```powershell
notepad TEST_COMMANDS.md
```

### **View Manual Checklist**
```powershell
notepad tests\manual_test_checklist.md
```

---

## 🔍 **Check Installation**

### **Check Python Version**
```powershell
python --version
# Should show: Python 3.13.x
```

### **Check UV Version**
```powershell
uv --version
# Should show: uv 0.9.21
```

### **Check Current Directory**
```powershell
pwd
# Should show: C:\Users\DELL\Desktop\Hackathone II Phase I
```

### **List Files**
```powershell
dir
# or
ls
```

---

## 🎨 **PowerShell Aliases (Optional)**

Add these to your PowerShell profile for shortcuts:

```powershell
# Open PowerShell profile
notepad $PROFILE

# Add these lines:
function todo { python "C:\Users\DELL\Desktop\Hackathone II Phase I\src\main.py" }
function todo-uv { uv run python "C:\Users\DELL\Desktop\Hackathone II Phase I\src\main.py" }
function todo-test { notepad "C:\Users\DELL\Desktop\Hackathone II Phase I\TESTING_GUIDE.md" }
function todo-dir { cd "C:\Users\DELL\Desktop\Hackathone II Phase I" }
```

Then you can just type:
```powershell
todo        # Run the app
todo-uv     # Run with UV
todo-test   # Open testing guide
todo-dir    # Go to project directory
```

---

## 🐛 **Troubleshooting**

### **Problem: "uv: command not found"**

**Solution 1: Use full path**
```powershell
C:/Users/DELL/.local/bin/uv.exe run python src/main.py
```

**Solution 2: Add UV to PATH**
```powershell
$env:Path += ";$env:USERPROFILE\.local\bin"
uv --version
```

**Solution 3: Just use Python directly**
```powershell
python src/main.py
```

---

### **Problem: "python: command not found"**

**Solution: Check Python installation**
```powershell
python --version

# If not found, use full path:
C:\Users\DELL\AppData\Local\Programs\Python\Python313\python.exe src/main.py
```

---

### **Problem: Unicode/Encoding Errors**

**Solution: Set UTF-8 encoding**
```powershell
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
python src/main.py
```

Or:
```powershell
chcp 65001
python src/main.py
```

---

### **Problem: File not found**

**Solution: Check you're in correct directory**
```powershell
# Check current location
pwd

# Navigate to project
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"

# Verify src/main.py exists
Test-Path src\main.py
# Should return: True

# Then run
python src/main.py
```

---

## ⚡ **One-Line Commands**

### **Quick Run**
```powershell
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"; python src/main.py
```

### **Run and Show README**
```powershell
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"; Start notepad README.md; python src/main.py
```

### **Run Test with Input**
```powershell
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"; @"
1
Test task
Test description
2
0
"@ | python src/main.py
```

---

## 📊 **Testing Scenarios for PowerShell**

### **Scenario 1: Basic CRUD (Copy All)**
```powershell
# Navigate to project
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"

# Run with test input
@"
1
Buy milk
From the store
2
5
1
3
1
Updated: Buy groceries

2
4
1
y
2
0
"@ | python src/main.py
```

---

### **Scenario 2: Error Testing (Copy All)**
```powershell
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"

@"
1

Empty title test
3
999

4
999

5
999

0
"@ | python src/main.py
```

---

### **Scenario 3: Interactive (Manual Testing)**
```powershell
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py

# Then manually test:
# 1 → Add task
# 2 → View tasks
# 5 → Toggle complete
# 3 → Update task
# 4 → Delete task
# 0 → Exit
```

---

## 🎯 **Most Common Commands**

```powershell
# 1. Run the app
python src/main.py

# 2. Run with UV
uv run python src/main.py

# 3. View help
notepad README.md

# 4. View tests
notepad TESTING_GUIDE.md

# 5. List files
ls

# 6. Check Python version
python --version
```

---

## 📝 **Quick Reference**

| What You Want | Command |
|---------------|---------|
| Run app | `python src/main.py` |
| Run with UV | `uv run python src/main.py` |
| View README | `notepad README.md` |
| View tests | `notepad TESTING_GUIDE.md` |
| Check Python | `python --version` |
| Check UV | `uv --version` |
| Go to project | `cd "C:\Users\DELL\Desktop\Hackathone II Phase I"` |

---

## ✨ **Ready to Test?**

**Copy and paste this command:**

```powershell
python src/main.py
```

**Or try a quick automated test:**

```powershell
@"
1
My first task
Testing the app
2
5
1
2
0
"@ | python src/main.py
```

---

**Now you know the correct commands! Try it! 🚀**
