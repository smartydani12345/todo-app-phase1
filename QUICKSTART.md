# Quick Start Guide

Get your Todo App running in **under 2 minutes**! ⚡

---

## 🚀 Fastest Way (No Setup)

Just run it directly:

```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
python src/main.py
```

That's it! The app will start immediately. 🎉

---

## 📦 With UV (Recommended for Clean Environment)

### Step 1: Install UV (30 seconds)

```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Step 2: Create Virtual Environment (5 seconds)

```bash
cd "C:\Users\DELL\Desktop\Hackathone II Phase I"
uv venv
```

### Step 3: Run the App (instant)

```bash
uv run python src/main.py
```

Done! No activation needed with `uv run`. 🚀

---

## 🧪 Quick Test (30 seconds)

Once the app is running, try this:

```
1. Press 1 → Add task
   Title: "Test task"
   Description: "My first task"

2. Press 2 → View tasks
   See your task listed!

3. Press 5 → Toggle completion
   Enter task ID: 1
   Task marked complete ✓

4. Press 0 → Exit
```

---

## 📚 Learn More

- **Full Testing Guide**: See [TESTING_GUIDE.md](TESTING_GUIDE.md)
- **UV Setup Details**: See [UV_SETUP.md](UV_SETUP.md)
- **Complete Documentation**: See [README.md](README.md)

---

## ❓ Need Help?

**App won't start?**
- Check Python version: `python --version` (need 3.13+)
- Try full path: `python C:\Users\DELL\Desktop\Hackathone II Phase I\src\main.py`

**UV not found?**
- Restart terminal after installing UV
- Or use direct method (no UV needed)

**Encoding errors?**
- The app automatically handles UTF-8 on Windows
- If issues persist, run: `chcp 65001` before starting

---

**Enjoy your Todo List Manager! 📝✨**
