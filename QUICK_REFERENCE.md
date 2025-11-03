# Quick Reference Card - One-Line Commands

## 🚀 Fastest Way to Run Scripts

### Linux/Mac
```bash
make main          # Brawl Stars bot
make utd           # UTD autofarm
make detect        # Detection test
```

### Windows
```cmd
run.bat main       # Brawl Stars bot
run.bat utd        # UTD autofarm
run.bat detect     # Detection test
```

### Cross-Platform (Python)
```bash
python3 quick_run.py main      # Brawl Stars bot
python3 quick_run.py utd       # UTD autofarm
python3 quick_run.py detect    # Detection test
```

---

## 📋 All Commands Cheat Sheet

| What You Want | Linux/Mac | Windows | Python |
|---------------|-----------|---------|--------|
| **Brawl Stars Bot** | `make main` | `run.bat main` | `python3 quick_run.py main` |
| **Detection Test** | `make detect` | `run.bat detect` | `python3 quick_run.py detect` |
| **HSF Finder** | `make hsf` | `run.bat hsf` | `python3 quick_run.py hsf` |
| **CUDA Test** | `make cuda` | `run.bat cuda` | `python3 quick_run.py cuda` |
| **UTD Autofarm** | `make utd` | `run.bat utd` | `python3 quick_run.py utd` |
| **UTD Launcher** | `make utd-start` | `run.bat utd-start` | `python3 quick_run.py utd-start` |
| **Position Finder** | `make utd-pos` | `run.bat utd-pos` | `python3 quick_run.py utd-pos` |
| **UTD Test** | `make utd-test` | `run.bat utd-test` | `python3 quick_run.py utd-test` |
| **Install Deps** | `make install` | `run.bat install` | `pip install -r requirements.txt` |
| **Clean Up** | `make clean` | `run.bat clean` | - |
| **Show Help** | `make help` | `run.bat help` | `python3 quick_run.py help` |

---

## ⚡ Super Short Aliases (Linux/Mac Only)

After running `source aliases.sh`, you can use:

```bash
bot              # Brawl Stars bot
detect           # Detection test
hsf              # HSF finder
cuda             # CUDA test
utd              # UTD autofarm
utd-start        # UTD launcher
utd-pos          # Position finder
utd-test         # UTD test
```

**Setup aliases:**
```bash
source aliases.sh
```

**Add to your shell permanently:**
```bash
echo "source $(pwd)/aliases.sh" >> ~/.bashrc    # For bash
echo "source $(pwd)/aliases.sh" >> ~/.zshrc     # For zsh
```

---

## 🎯 Common Workflows

### First Time Setup
```bash
# Linux/Mac
make install-all

# Windows
run.bat install
run.bat install-utd

# Python
pip install -r requirements.txt
pip install -r utd_requirements.txt
```

### Test Your Setup
```bash
# Linux/Mac
make cuda          # Test GPU
make utd-test      # Test UTD dependencies

# Windows
run.bat cuda
run.bat utd-test

# Python
python3 quick_run.py cuda
python3 quick_run.py utd-test
```

### Run Brawl Stars Bot
```bash
# Linux/Mac
make main

# Windows
run.bat main

# Python
python3 quick_run.py main

# Direct
python3 main.py
```

### Run UTD Autofarm
```bash
# Linux/Mac
make utd

# Windows
run.bat utd

# Python
python3 quick_run.py utd

# Direct
python3 roblox_utd_autofarm.py
```

### Find Tower Positions
```bash
# Linux/Mac
make utd-pos

# Windows
run.bat utd-pos

# Python
python3 quick_run.py utd-pos

# Direct
python3 utd_position_finder.py
```

---

## 🔧 Troubleshooting

### Command Not Found

**Problem:** `make: command not found`
```bash
# Solution: Use Python runner instead
python3 quick_run.py main
```

**Problem:** `Permission denied`
```bash
# Solution: Make scripts executable
chmod +x run.sh quick_run.py aliases.sh
```

### Script Not Found

**Problem:** Script file not found
```bash
# Solution: Make sure you're in the project directory
cd /vercel/sandbox
ls -la *.py    # Verify scripts exist
```

### Dependencies Missing

**Problem:** Import errors when running scripts
```bash
# Solution: Install dependencies
make install-all
# OR
pip install -r requirements.txt
pip install -r utd_requirements.txt
```

---

## 📁 File Overview

| File | Purpose |
|------|---------|
| `Makefile` | Make commands for Linux/Mac |
| `run.bat` | Batch script for Windows |
| `run.sh` | Shell script for Linux/Mac |
| `quick_run.py` | Cross-platform Python launcher |
| `aliases.sh` | Bash aliases for super short commands |
| `ONE_LINE_SCRIPTS.md` | Full documentation |
| `QUICK_REFERENCE.md` | This file - quick reference |

---

## 💡 Pro Tips

1. **Use Tab Completion**: Most shells support tab completion for commands
   ```bash
   make ma<TAB>    # Completes to "make main"
   ```

2. **Create Your Own Aliases**: Edit `aliases.sh` to add custom shortcuts

3. **Chain Commands**: Run multiple commands in sequence
   ```bash
   make install && make cuda && make main
   ```

4. **Background Execution**: Run scripts in background (Linux/Mac)
   ```bash
   make main &
   ```

5. **Check Help Anytime**:
   ```bash
   make help
   run.bat help
   python3 quick_run.py help
   ```

---

## 🎓 Learning Path

1. **Start Here**: `make help` or `run.bat help`
2. **Test Setup**: `make utd-test` or `run.bat utd-test`
3. **Try Detection**: `make detect` or `run.bat detect`
4. **Run Main Bot**: `make main` or `run.bat main`
5. **Explore UTD**: `make utd-start` or `run.bat utd-start`

---

## 📞 Need More Help?

- **Full Documentation**: See `ONE_LINE_SCRIPTS.md`
- **Brawl Stars Bot**: See `README.md`
- **UTD Bot**: See `UTD_README.md`
- **Quick Start**: See `QUICKSTART.md`
- **Installation**: See `INSTALLATION.txt`

---

**Remember:** The shortest commands are:
- `make main` (Linux/Mac)
- `run.bat main` (Windows)
- `bot` (after `source aliases.sh`)

Happy botting! 🎮🤖
