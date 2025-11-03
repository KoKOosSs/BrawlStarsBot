#!/usr/bin/env python3
"""
Interactive Launcher Menu
Simple menu interface to run all Python scripts
"""

import os
import sys
import subprocess


def clear_screen():
    """Clear the console screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header():
    """Print the header"""
    print("=" * 70)
    print("  Python Bot Scripts - Interactive Launcher")
    print("=" * 70)
    print()


def print_menu():
    """Print the main menu"""
    print("Select a script to run:\n")
    print("Brawl Stars Bot:")
    print("  1. Main Bot (main.py)")
    print("  2. Detection Test (detection_test.py)")
    print("  3. Height Scale Factor Finder (hsf_finder.py)")
    print("  4. CUDA/GPU Test (cuda_test.py)")
    print()
    print("Roblox UTD Bot:")
    print("  5. UTD Autofarm (roblox_utd_autofarm.py)")
    print("  6. UTD Launcher Menu (start_utd_bot.py)")
    print("  7. Position Finder (utd_position_finder.py)")
    print("  8. UTD Dependency Test (utd_test.py)")
    print()
    print("Utilities:")
    print("  9. Install Dependencies")
    print("  10. View Documentation")
    print("  11. Exit")
    print()


def run_script(script_name, description):
    """Run a Python script"""
    try:
        print(f"\n{'=' * 70}")
        print(f"  {description}")
        print(f"  Running: {script_name}")
        print("=" * 70)
        print()
        subprocess.run([sys.executable, script_name], check=True)
        print()
        print("=" * 70)
        input("\nPress Enter to continue...")
    except subprocess.CalledProcessError as e:
        print(f"\nError running {script_name}: {e}")
        input("\nPress Enter to continue...")
    except FileNotFoundError:
        print(f"\nError: {script_name} not found!")
        input("\nPress Enter to continue...")
    except KeyboardInterrupt:
        print("\n\nScript interrupted by user")
        input("\nPress Enter to continue...")


def install_dependencies():
    """Install dependencies"""
    print("\n" + "=" * 70)
    print("  Install Dependencies")
    print("=" * 70)
    print("\nSelect which dependencies to install:")
    print("  1. Brawl Stars Bot (requirements.txt)")
    print("  2. UTD Bot (utd_requirements.txt)")
    print("  3. All dependencies")
    print("  4. Cancel")
    print()
    
    choice = input("Enter your choice (1-4): ").strip()
    
    try:
        if choice == '1':
            print("\nInstalling Brawl Stars bot dependencies...")
            subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
            print("\n✓ Installation complete!")
        elif choice == '2':
            print("\nInstalling UTD bot dependencies...")
            subprocess.run([sys.executable, "-m", "pip", "install", "-r", "utd_requirements.txt"], check=True)
            print("\n✓ Installation complete!")
        elif choice == '3':
            print("\nInstalling all dependencies...")
            subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
            subprocess.run([sys.executable, "-m", "pip", "install", "-r", "utd_requirements.txt"], check=True)
            print("\n✓ Installation complete!")
        elif choice == '4':
            print("\nCancelled.")
        else:
            print("\nInvalid choice!")
    except Exception as e:
        print(f"\nError during installation: {e}")
    
    input("\nPress Enter to continue...")


def view_documentation():
    """View documentation"""
    print("\n" + "=" * 70)
    print("  Documentation")
    print("=" * 70)
    print("\nAvailable documentation:")
    print("  1. One-Line Scripts Guide (ONE_LINE_SCRIPTS.md)")
    print("  2. Quick Reference (QUICK_REFERENCE.md)")
    print("  3. Brawl Stars Bot README (README.md)")
    print("  4. UTD Bot README (UTD_README.md)")
    print("  5. Quick Start Guide (QUICKSTART.md)")
    print("  6. Installation Guide (INSTALLATION.txt)")
    print("  7. Back to main menu")
    print()
    
    choice = input("Enter your choice (1-7): ").strip()
    
    docs = {
        '1': 'ONE_LINE_SCRIPTS.md',
        '2': 'QUICK_REFERENCE.md',
        '3': 'README.md',
        '4': 'UTD_README.md',
        '5': 'QUICKSTART.md',
        '6': 'INSTALLATION.txt'
    }
    
    if choice in docs:
        filename = docs[choice]
        if os.path.exists(filename):
            print(f"\n{'=' * 70}")
            print(f"  {filename}")
            print("=" * 70)
            print()
            with open(filename, 'r') as f:
                print(f.read())
            print("=" * 70)
        else:
            print(f"\nFile not found: {filename}")
        input("\nPress Enter to continue...")
    elif choice == '7':
        return
    else:
        print("\nInvalid choice!")
        input("\nPress Enter to continue...")


def main():
    """Main launcher loop"""
    scripts = {
        '1': ('main.py', 'Main Brawl Stars Bot'),
        '2': ('detection_test.py', 'Detection Test'),
        '3': ('hsf_finder.py', 'Height Scale Factor Finder'),
        '4': ('cuda_test.py', 'CUDA/GPU Test'),
        '5': ('roblox_utd_autofarm.py', 'UTD Autofarm Bot'),
        '6': ('start_utd_bot.py', 'UTD Launcher Menu'),
        '7': ('utd_position_finder.py', 'UTD Position Finder'),
        '8': ('utd_test.py', 'UTD Dependency Test')
    }
    
    while True:
        clear_screen()
        print_header()
        print_menu()
        
        choice = input("Enter your choice (1-11): ").strip()
        
        if choice in scripts:
            script_name, description = scripts[choice]
            run_script(script_name, description)
        elif choice == '9':
            install_dependencies()
        elif choice == '10':
            view_documentation()
        elif choice == '11':
            print("\nExiting launcher...")
            print("Happy botting! 🎮🤖")
            break
        else:
            print("\nInvalid choice! Please enter 1-11.")
            input("Press Enter to continue...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nLauncher interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")
        input("Press Enter to exit...")
        sys.exit(1)
