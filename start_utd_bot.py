"""
Simple Launcher for Roblox UTD Bot
Provides a menu interface to run different bot tools
"""

import os
import sys
import subprocess


def clear_screen():
    """Clear the console screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header():
    """Print the header"""
    print("="*60)
    print("  Roblox Ultimate Tower Defense - Autofarm Bot Launcher")
    print("="*60)
    print()


def print_menu():
    """Print the main menu"""
    print("Select an option:")
    print()
    print("  1. Test Setup (Check dependencies)")
    print("  2. Find Tower Positions (Position finder tool)")
    print("  3. Start Autofarm Bot (Main bot)")
    print("  4. View Configuration (Show current config)")
    print("  5. Quick Start Guide (Open guide)")
    print("  6. Full Documentation (Open README)")
    print("  7. Exit")
    print()


def run_script(script_name):
    """Run a Python script"""
    try:
        print(f"\nRunning {script_name}...\n")
        print("="*60)
        subprocess.run([sys.executable, script_name], check=True)
        print("="*60)
        input("\nPress Enter to continue...")
    except subprocess.CalledProcessError as e:
        print(f"\nError running {script_name}: {e}")
        input("\nPress Enter to continue...")
    except FileNotFoundError:
        print(f"\nError: {script_name} not found!")
        input("\nPress Enter to continue...")


def view_file(filename):
    """View a file's contents"""
    try:
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                content = f.read()
            print(f"\n{'='*60}")
            print(f"  {filename}")
            print("="*60)
            print(content)
            print("="*60)
        else:
            print(f"\nFile not found: {filename}")
        input("\nPress Enter to continue...")
    except Exception as e:
        print(f"\nError reading {filename}: {e}")
        input("\nPress Enter to continue...")


def main():
    """Main launcher loop"""
    while True:
        clear_screen()
        print_header()
        print_menu()
        
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == '1':
            # Test setup
            run_script('utd_test.py')
        
        elif choice == '2':
            # Position finder
            print("\n" + "="*60)
            print("Position Finder Tool")
            print("="*60)
            print("\nInstructions:")
            print("1. Open Roblox and join Ultimate Tower Defense")
            print("2. Enter a game or practice mode")
            print("3. Move mouse to tower placement positions")
            print("4. Press SPACE to record each position")
            print("5. Press ESC when done")
            print("\nPress Enter to start...")
            input()
            run_script('utd_position_finder.py')
        
        elif choice == '3':
            # Start bot
            print("\n" + "="*60)
            print("Starting Autofarm Bot")
            print("="*60)
            print("\nMake sure:")
            print("  ✓ Roblox is running")
            print("  ✓ You're in the UTD lobby")
            print("  ✓ Configuration is set up")
            print("\nControls:")
            print("  P - Pause/Resume")
            print("  Q - Quit")
            print("\nPress Enter to start the bot...")
            input()
            run_script('roblox_utd_autofarm.py')
        
        elif choice == '4':
            # View config
            view_file('utd_config.json')
        
        elif choice == '5':
            # Quick start guide
            view_file('QUICKSTART.md')
        
        elif choice == '6':
            # Full documentation
            view_file('UTD_README.md')
        
        elif choice == '7':
            # Exit
            print("\nExiting launcher...")
            print("Happy farming! 🎮")
            break
        
        else:
            print("\nInvalid choice! Please enter 1-7.")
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
