# Command Reference

You're in: `C:\Users\DELL\Desktop\Hackathone II Phase I`

## 🚀 Running the App

### **Quick Start** (No setup needed)
```bash
python src/main.py
```

### **With UV** (Recommended)
```bash
C:/Users/DELL/.local/bin/uv.exe run python src/main.py
```

### **With Virtual Environment**
```bash
# Activate first
.venv\Scripts\Activate.ps1

# Then run
python src/main.py

# Deactivate when done
deactivate
```

---

## 📖 Documentation

### **Quick Start Guide** (2 min read)
```bash
notepad QUICKSTART.md
```

### **Full README** (15 min read)
```bash
notepad README.md
```

### **Testing Guide** (5 min read)
```bash
notepad TESTING_GUIDE.md
```

### **UV Setup Guide** (10 min read)
```bash
notepad UV_SETUP.md
```

### **Manual Test Checklist** (Reference)
```bash
notepad tests/manual_test_checklist.md
```

---

## 🔍 Viewing Source Code

### **Main Application**
```bash
notepad src/main.py
```

### **Data Models**
```bash
notepad src/models.py
```

### **Storage Layer**
```bash
notepad src/storage.py
```

### **Business Logic**
```bash
notepad src/operations.py
```

### **User Interface**
```bash
notepad src/ui.py
```

---

## 🧪 Testing

### **Run Interactive Test**
```bash
python src/main.py
# Then follow TESTING_GUIDE.md scenarios
```

### **Quick Test** (30 seconds)
```bash
python src/main.py
# Try: Add task → View → Toggle → Exit
```

### **Open Test Checklist**
```bash
notepad tests/manual_test_checklist.md
```

---

## 🛠️ UV Commands

### **Check UV Version**
```bash
C:/Users/DELL/.local/bin/uv.exe --version
```

### **Create Virtual Environment**
```bash
C:/Users/DELL/.local/bin/uv.exe venv
```

### **Run with UV** (No activation needed)
```bash
C:/Users/DELL/.local/bin/uv.exe run python src/main.py
```

### **Install Dependencies** (if needed in future)
```bash
C:/Users/DELL/.local/bin/uv.exe pip install <package>
```

---

## 📂 Project Structure

```
.
├── src/                    # Source code (5 files)
│   ├── main.py            # Entry point
│   ├── models.py          # Task model
│   ├── storage.py         # Data storage
│   ├── operations.py      # Business logic
│   └── ui.py              # User interface
├── tests/                 # Test files
│   └── manual_test_checklist.md
├── specs/                 # Requirements
├── plans/                 # Architecture
├── tasks/                 # Implementation tasks
├── .venv/                 # Virtual environment
├── README.md              # Main documentation
├── QUICKSTART.md          # Quick start guide
├── TESTING_GUIDE.md       # Testing scenarios
├── UV_SETUP.md            # UV documentation
├── pyproject.toml         # Project metadata
└── .python-version        # Python version (3.13)
```

---

## 💡 Quick Tips

### **Running Tests**
```bash
# Quick test (30 sec)
python src/main.py
# Options: 1=Add, 2=View, 5=Toggle, 0=Exit

# Full test (15 min)
python src/main.py
# Follow scenarios in TESTING_GUIDE.md
```

### **Viewing Logs**
```bash
# View all files
ls -la

# View source files
ls -lh src/

# View documentation
ls -1 *.md
```

### **Git Commands** (if using git)
```bash
# Check status
git status

# View branch
git branch

# View commit history
git log --oneline
```

---

## 🎯 Common Tasks

### **Task 1: Test the app**
```bash
python src/main.py
```

### **Task 2: Read documentation**
```bash
notepad QUICKSTART.md
```

### **Task 3: View source code**
```bash
notepad src/main.py
```

### **Task 4: Run with UV**
```bash
C:/Users/DELL/.local/bin/uv.exe run python src/main.py
```

### **Task 5: Follow testing guide**
```bash
notepad TESTING_GUIDE.md
python src/main.py
```

---

## ⚡ Shortcuts

Create aliases for easier access (PowerShell):

```powershell
# Add to your PowerShell profile
function todo { python "C:\Users\DELL\Desktop\Hackathone II Phase I\src\main.py" }
function todo-uv { C:/Users/DELL/.local/bin/uv.exe run python src/main.py }
function todo-test { notepad "C:\Users\DELL\Desktop\Hackathone II Phase I\TESTING_GUIDE.md" }
```

Then just run:
```bash
todo        # Run app
todo-uv     # Run with UV
todo-test   # Open testing guide
```

---

## 📊 Status Check

### **Verify Everything Works**
```bash
# 1. Check Python version
python --version

# 2. Check UV version
C:/Users/DELL/.local/bin/uv.exe --version

# 3. Check virtual environment exists
ls .venv

# 4. Run the app
python src/main.py
```

---

## 🆘 Troubleshooting

### **App won't start**
```bash
# Check you're in the right directory
pwd
# Should show: /c/Users/DELL/Desktop/Hackathone II Phase I

# Try full path
python "C:\Users\DELL\Desktop\Hackathone II Phase I\src\main.py"
```

### **UV not found**
```bash
# Use full path
C:/Users/DELL/.local/bin/uv.exe --version
```

### **Encoding errors**
```bash
# Set UTF-8 encoding (Windows)
chcp 65001

# Then run
python src/main.py
```

---

**Everything you need is here! Choose a command and try it out! 🚀**
