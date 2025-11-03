# One-Line Script Runners

This document explains how to run all Python scripts with simple one-line commands.

## 🚀 Quick Start

You now have **3 ways** to run scripts with one-line commands:

### Method 1: Using Makefile (Recommended)
```bash
make main          # Run main Brawl Stars bot
make utd           # Run Roblox UTD autofarm
make test          # Run detection test
make help          # Show all available commands
```

### Method 2: Using Python Quick Runner
```bash
python3 quick_run.py main      # Run main Brawl Stars bot
python3 quick_run.py utd       # Run Roblox UTD autofarm
python3 quick_run.py test      # Run detection test
python3 quick_run.py help      # Show all available commands
```

### Method 3: Using Shell Script (Linux/Mac)
```bash
./run.sh main      # Run main Brawl Stars bot
./run.sh utd       # Run Roblox UTD autofarm
./run.sh test      # Run detection test
./run.sh           # Show all available commands
```

---

## 📋 Available Commands

### Brawl Stars Bot Commands

| Command | Script | Description |
|---------|--------|-------------|
| `make main` | main.py | Run main Brawl Stars bot |
| `make bot` | main.py | Run main Brawl Stars bot (alias) |
| `make detect` | detection_test.py | Run detection test |
| `make hsf` | hsf_finder.py | Run height scale factor finder |
| `make cuda` | cuda_test.py | Test CUDA/GPU availability |

### Roblox UTD Bot Commands

| Command | Script | Description |
|---------|--------|-------------|
| `make utd` | roblox_utd_autofarm.py | Run Roblox UTD autofarm bot |
| `make utd-start` | start_utd_bot.py | Run UTD bot launcher menu |
| `make utd-pos` | utd_position_finder.py | Run UTD position finder tool |
| `make utd-test` | utd_test.py | Test UTD bot dependencies |

### Utility Commands

| Command | Description |
|---------|-------------|
| `make install` | Install Brawl Stars bot dependencies |
| `make install-utd` | Install UTD bot dependencies |
| `make install-all` | Install all dependencies |
| `make clean` | Clean up temporary files |
| `make help` | Show all available commands |

---

## 💡 Examples

### Running the Main Bot
```bash
# Any of these work:
make main
make bot
make start
python3 quick_run.py main
./run.sh main
```

### Running Detection Test
```bash
# Any of these work:
make detect
make test
python3 quick_run.py detect
./run.sh test
```

### Running UTD Autofarm
```bash
# Any of these work:
make utd
make tower
python3 quick_run.py utd
./run.sh utd
```

### Installing Dependencies
```bash
# Install Brawl Stars bot dependencies
make install

# Install UTD bot dependencies
make install-utd

# Install all dependencies
make install-all
```

### Cleaning Up
```bash
# Remove temporary files
make clean
```

---

## 🔧 Setup

### First Time Setup

1. **Make scripts executable** (Linux/Mac only):
   ```bash
   chmod +x run.sh quick_run.py
   ```

2. **Install dependencies**:
   ```bash
   make install-all
   # OR
   pip install -r requirements.txt
   pip install -r utd_requirements.txt
   ```

3. **Test your setup**:
   ```bash
   make utd-test    # Test UTD bot dependencies
   make cuda        # Test CUDA/GPU availability
   ```

---

## 📝 Direct Python Commands

If you prefer to run scripts directly:

```bash
# Brawl Stars Bot
python3 main.py                    # Main bot
python3 detection_test.py          # Detection test
python3 hsf_finder.py              # Height scale factor finder
python3 cuda_test.py               # CUDA test

# Roblox UTD Bot
python3 roblox_utd_autofarm.py     # UTD autofarm
python3 start_utd_bot.py           # UTD launcher
python3 utd_position_finder.py     # Position finder
python3 utd_test.py                # Dependency test
```

---

## 🎯 Which Method Should I Use?

- **Makefile** (`make`): Best for quick, simple commands. Works on Linux/Mac/Windows (with make installed)
- **Python Quick Runner**: Cross-platform, works everywhere Python is installed
- **Shell Script**: Linux/Mac only, but very fast and lightweight
- **Direct Python**: When you need full control or want to pass custom arguments

---

## 🐛 Troubleshooting

### "make: command not found"
Install make or use the Python quick runner instead:
```bash
python3 quick_run.py main
```

### "Permission denied" on Linux/Mac
Make scripts executable:
```bash
chmod +x run.sh quick_run.py
```

### Scripts not found
Make sure you're in the project directory:
```bash
cd /vercel/sandbox
```

---

## 📚 Additional Resources

- **Brawl Stars Bot**: See `README.md` for detailed documentation
- **UTD Bot**: See `UTD_README.md` for UTD-specific documentation
- **Quick Start**: See `QUICKSTART.md` for getting started guide
- **Installation**: See `INSTALLATION.txt` for setup instructions

---

## ✨ Summary

**Shortest commands to run scripts:**

```bash
make main          # Brawl Stars bot
make utd           # UTD autofarm
make detect        # Detection test
make hsf           # Height scale factor finder
make utd-pos       # Position finder
make help          # Show all commands
```

That's it! Now you can run any script with just one simple command! 🎉
