# How to Run Scripts - Complete Guide

## 🎯 TL;DR - Quickest Way

```bash
# Linux/Mac
./run.sh main          # Run any script

# Windows
run.bat main           # Run any script

# Anywhere
python3 quick_run.py main    # Run any script
python3 launcher.py          # Interactive menu
```

---

## 📋 All Methods to Run Scripts

### Method 1: Shell Script (Linux/Mac) ⭐ RECOMMENDED
```bash
./run.sh main          # Brawl Stars bot
./run.sh utd           # UTD autofarm
./run.sh detect        # Detection test
./run.sh               # Show help
```

### Method 2: Batch File (Windows) ⭐ RECOMMENDED
```cmd
run.bat main           # Brawl Stars bot
run.bat utd            # UTD autofarm
run.bat detect         # Detection test
run.bat help           # Show help
```

### Method 3: Python Quick Runner (Cross-Platform)
```bash
python3 quick_run.py main      # Brawl Stars bot
python3 quick_run.py utd       # UTD autofarm
python3 quick_run.py detect    # Detection test
python3 quick_run.py help      # Show help
```

### Method 4: Interactive Launcher (Cross-Platform) ⭐ EASIEST
```bash
python3 launcher.py
```
Then select from the menu!

### Method 5: Makefile (Linux/Mac with make installed)
```bash
make main              # Brawl Stars bot
make utd               # UTD autofarm
make detect            # Detection test
make help              # Show help
```

### Method 6: Bash Aliases (Linux/Mac)
```bash
source aliases.sh      # Load aliases
bot                    # Brawl Stars bot
utd                    # UTD autofarm
detect                 # Detection test
```

### Method 7: Direct Python (Traditional)
```bash
python3 main.py                    # Brawl Stars bot
python3 roblox_utd_autofarm.py     # UTD autofarm
python3 detection_test.py          # Detection test
```

---

## 🚀 Quick Start for Beginners

### Step 1: Choose Your Method

**Easiest (Interactive Menu):**
```bash
python3 launcher.py
```

**Quick Commands:**
- Linux/Mac: `./run.sh main`
- Windows: `run.bat main`

### Step 2: Run Your First Script

**Test your setup:**
```bash
# Linux/Mac
./run.sh utd-test

# Windows
run.bat utd-test

# Anywhere
python3 quick_run.py utd-test
```

**Run detection test:**
```bash
# Linux/Mac
./run.sh detect

# Windows
run.bat detect

# Anywhere
python3 quick_run.py detect
```

**Run main bot:**
```bash
# Linux/Mac
./run.sh main

# Windows
run.bat main

# Anywhere
python3 quick_run.py main
```

---

## 📖 Complete Command Reference

### Brawl Stars Bot Commands

| Command | Script | Description |
|---------|--------|-------------|
| `main` | main.py | Run main Brawl Stars bot |
| `bot` | main.py | Alias for main |
| `start` | main.py | Alias for main |
| `detect` | detection_test.py | Run detection test |
| `detection` | detection_test.py | Alias for detect |
| `test` | detection_test.py | Alias for detect |
| `hsf` | hsf_finder.py | Height scale factor finder |
| `height` | hsf_finder.py | Alias for hsf |
| `cuda` | cuda_test.py | Test CUDA/GPU |
| `gpu` | cuda_test.py | Alias for cuda |

### Roblox UTD Bot Commands

| Command | Script | Description |
|---------|--------|-------------|
| `utd` | roblox_utd_autofarm.py | Run UTD autofarm |
| `tower` | roblox_utd_autofarm.py | Alias for utd |
| `utd-start` | start_utd_bot.py | UTD launcher menu |
| `launcher` | start_utd_bot.py | Alias for utd-start |
| `utd-pos` | utd_position_finder.py | Position finder |
| `positions` | utd_position_finder.py | Alias for utd-pos |
| `utd-test` | utd_test.py | Test dependencies |
| `test-utd` | utd_test.py | Alias for utd-test |

### Utility Commands

| Command | Description |
|---------|-------------|
| `install` | Install Brawl Stars dependencies |
| `install-utd` | Install UTD dependencies |
| `clean` | Clean temporary files |
| `help` | Show help message |

---

## 💡 Examples

### Example 1: First Time Setup
```bash
# Install dependencies
./run.sh install              # Linux/Mac
run.bat install               # Windows
python3 quick_run.py install  # Anywhere

# Test setup
./run.sh utd-test             # Linux/Mac
run.bat utd-test              # Windows
python3 quick_run.py utd-test # Anywhere
```

### Example 2: Run Brawl Stars Bot
```bash
# Quick way
./run.sh main                 # Linux/Mac
run.bat main                  # Windows

# Interactive way
python3 launcher.py           # Then select option 1

# Traditional way
python3 main.py
```

### Example 3: Run UTD Autofarm
```bash
# Quick way
./run.sh utd                  # Linux/Mac
run.bat utd                   # Windows

# Interactive way
python3 launcher.py           # Then select option 5

# Traditional way
python3 roblox_utd_autofarm.py
```

### Example 4: Find Tower Positions
```bash
# Quick way
./run.sh utd-pos              # Linux/Mac
run.bat utd-pos               # Windows

# Interactive way
python3 launcher.py           # Then select option 7

# Traditional way
python3 utd_position_finder.py
```

### Example 5: Using Aliases (Linux/Mac)
```bash
# Load aliases
source aliases.sh

# Now use short commands
bot                           # Brawl Stars bot
utd                           # UTD autofarm
detect                        # Detection test
hsf                           # HSF finder
```

---

## 🔧 Setup Instructions

### Linux/Mac Setup

1. **Make scripts executable:**
   ```bash
   chmod +x run.sh quick_run.py launcher.py aliases.sh
   ```

2. **Test the runner:**
   ```bash
   ./run.sh
   ```

3. **Optional: Load aliases:**
   ```bash
   source aliases.sh
   ```

4. **Optional: Make aliases permanent:**
   ```bash
   echo "source $(pwd)/aliases.sh" >> ~/.bashrc    # For bash
   echo "source $(pwd)/aliases.sh" >> ~/.zshrc     # For zsh
   ```

### Windows Setup

1. **No setup needed!** Just use:
   ```cmd
   run.bat help
   ```

2. **Or use Python launcher:**
   ```cmd
   python launcher.py
   ```

### Cross-Platform Setup

1. **Use Python launcher:**
   ```bash
   python3 launcher.py
   ```

2. **Or use quick runner:**
   ```bash
   python3 quick_run.py help
   ```

---

## 🎓 Which Method Should I Use?

### For Beginners
✅ **Use Interactive Launcher:**
```bash
python3 launcher.py
```
- Easy menu interface
- No need to remember commands
- Works everywhere

### For Quick Access
✅ **Use Shell/Batch Scripts:**
```bash
./run.sh main      # Linux/Mac
run.bat main       # Windows
```
- Fast and simple
- Easy to remember
- Platform-specific

### For Power Users
✅ **Use Aliases (Linux/Mac):**
```bash
source aliases.sh
bot                # Super short!
```
- Shortest commands
- Fast execution
- Requires setup

### For Automation
✅ **Use Direct Python:**
```bash
python3 main.py
```
- Full control
- Easy to script
- Traditional method

---

## 🐛 Troubleshooting

### "Permission denied" (Linux/Mac)
```bash
chmod +x run.sh quick_run.py launcher.py aliases.sh
```

### "Command not found"
Use Python launcher instead:
```bash
python3 launcher.py
# or
python3 quick_run.py main
```

### "Script not found"
Make sure you're in the project directory:
```bash
cd /vercel/sandbox
ls -la *.py    # Verify scripts exist
```

### "Import errors"
Install dependencies:
```bash
./run.sh install              # Linux/Mac
run.bat install               # Windows
pip install -r requirements.txt  # Direct
```

---

## 📁 Files Overview

| File | Purpose | Platform |
|------|---------|----------|
| `launcher.py` | Interactive menu | All |
| `quick_run.py` | Command-line launcher | All |
| `run.sh` | Shell script | Linux/Mac |
| `run.bat` | Batch script | Windows |
| `Makefile` | Make commands | Linux/Mac (with make) |
| `aliases.sh` | Bash aliases | Linux/Mac |

---

## 📚 Documentation

- **ONE_LINE_SCRIPTS.md** - Complete guide
- **QUICK_REFERENCE.md** - Quick reference card
- **HOW_TO_RUN.md** - This file
- **RUN_SCRIPTS.txt** - Text version
- **README.md** - Brawl Stars bot docs
- **UTD_README.md** - UTD bot docs
- **QUICKSTART.md** - Quick start guide

---

## ✨ Summary

**The EASIEST way:**
```bash
python3 launcher.py
```

**The QUICKEST way:**
```bash
./run.sh main      # Linux/Mac
run.bat main       # Windows
```

**The SHORTEST way (after setup):**
```bash
source aliases.sh
bot                # That's it!
```

Choose what works best for you! 🎮🤖

---

**Need help?** Run:
```bash
./run.sh help
run.bat help
python3 quick_run.py help
python3 launcher.py
```

Happy botting! 🚀
