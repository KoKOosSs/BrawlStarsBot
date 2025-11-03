#!/usr/bin/env python3
"""
Quick Run Script - One-line launcher for all Python scripts
Usage: python3 quick_run.py [command]
"""

import sys
import subprocess

SCRIPTS = {
    'main': ('main.py', 'Run main Brawl Stars bot'),
    'bot': ('main.py', 'Run main Brawl Stars bot (alias)'),
    'start': ('main.py', 'Run main Brawl Stars bot (alias)'),
    'cuda': ('cuda_test.py', 'Test CUDA/GPU availability'),
    'gpu': ('cuda_test.py', 'Test CUDA/GPU availability (alias)'),
    'detect': ('detection_test.py', 'Run detection test'),
    'detection': ('detection_test.py', 'Run detection test (alias)'),
    'test': ('detection_test.py', 'Run detection test (alias)'),
    'hsf': ('hsf_finder.py', 'Run height scale factor finder'),
    'height': ('hsf_finder.py', 'Run height scale factor finder (alias)'),
    'utd': ('roblox_utd_autofarm.py', 'Run Roblox UTD autofarm bot'),
    'tower': ('roblox_utd_autofarm.py', 'Run Roblox UTD autofarm bot (alias)'),
    'utd-start': ('start_utd_bot.py', 'Run UTD bot launcher menu'),
    'launcher': ('start_utd_bot.py', 'Run UTD bot launcher menu (alias)'),
    'utd-pos': ('utd_position_finder.py', 'Run UTD position finder tool'),
    'positions': ('utd_position_finder.py', 'Run UTD position finder tool (alias)'),
    'utd-test': ('utd_test.py', 'Test UTD bot dependencies'),
    'test-utd': ('utd_test.py', 'Test UTD bot dependencies (alias)'),
}

def show_help():
    """Display help message"""
    print("="*70)
    print("Quick Run Script - One-line launcher for all Python scripts")
    print("="*70)
    print("\nUsage: python3 quick_run.py [command]")
    print("\nAvailable commands:\n")
    
    # Group commands
    print("Brawl Stars Bot:")
    print("  main, bot, start      - Run main Brawl Stars bot")
    print("  detect, detection     - Run detection test")
    print("  hsf, height           - Run height scale factor finder")
    print("  cuda, gpu             - Test CUDA/GPU availability")
    print()
    
    print("Roblox UTD Bot:")
    print("  utd, tower            - Run Roblox UTD autofarm bot")
    print("  utd-start, launcher   - Run UTD bot launcher menu")
    print("  utd-pos, positions    - Run UTD position finder tool")
    print("  utd-test, test-utd    - Test UTD bot dependencies")
    print()
    
    print("Examples:")
    print("  python3 quick_run.py main         # Start the main bot")
    print("  python3 quick_run.py utd          # Start UTD autofarm")
    print("  python3 quick_run.py test         # Run detection test")
    print("="*70)

def run_script(script_name):
    """Run a Python script"""
    try:
        subprocess.run([sys.executable, script_name], check=True)
    except subprocess.CalledProcessError as e:
        print(f"\nError running {script_name}: {e}")
        sys.exit(1)
    except FileNotFoundError:
        print(f"\nError: {script_name} not found!")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nScript interrupted by user")
        sys.exit(0)

def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        show_help()
        sys.exit(0)
    
    command = sys.argv[1].lower()
    
    if command in ['help', '-h', '--help', '?']:
        show_help()
        sys.exit(0)
    
    if command in SCRIPTS:
        script_name, description = SCRIPTS[command]
        print(f"\n🚀 {description}")
        print(f"Running: {script_name}\n")
        print("="*70)
        run_script(script_name)
    else:
        print(f"❌ Unknown command: {command}")
        print("\nRun 'python3 quick_run.py help' to see available commands")
        sys.exit(1)

if __name__ == "__main__":
    main()
