"""
Test Script for Roblox UTD Bot
Verifies that all dependencies are installed and working
"""

import sys

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    
    modules = {
        'pyautogui': 'PyAutoGUI',
        'cv2': 'OpenCV (opencv-python)',
        'numpy': 'NumPy',
        'keyboard': 'keyboard',
        'win32gui': 'PyWin32',
        'json': 'JSON (built-in)',
        'threading': 'Threading (built-in)',
        'time': 'Time (built-in)'
    }
    
    failed = []
    
    for module, name in modules.items():
        try:
            __import__(module)
            print(f"  ✓ {name}")
        except ImportError as e:
            print(f"  ✗ {name} - {e}")
            failed.append(name)
    
    return failed


def test_pyautogui():
    """Test PyAutoGUI functionality"""
    print("\nTesting PyAutoGUI...")
    try:
        import pyautogui as py
        
        # Test screen size detection
        screen_width, screen_height = py.size()
        print(f"  ✓ Screen size: {screen_width}x{screen_height}")
        
        # Test mouse position
        x, y = py.position()
        print(f"  ✓ Mouse position: ({x}, {y})")
        
        return True
    except Exception as e:
        print(f"  ✗ PyAutoGUI test failed: {e}")
        return False


def test_opencv():
    """Test OpenCV functionality"""
    print("\nTesting OpenCV...")
    try:
        import cv2 as cv
        import numpy as np
        
        # Create a test image
        img = np.zeros((100, 100, 3), dtype=np.uint8)
        print(f"  ✓ OpenCV version: {cv.__version__}")
        print(f"  ✓ Created test image: {img.shape}")
        
        return True
    except Exception as e:
        print(f"  ✗ OpenCV test failed: {e}")
        return False


def test_keyboard():
    """Test keyboard module"""
    print("\nTesting keyboard module...")
    try:
        import keyboard
        print("  ✓ Keyboard module loaded")
        print("  ⚠ Note: Keyboard module requires admin privileges on some systems")
        return True
    except Exception as e:
        print(f"  ✗ Keyboard test failed: {e}")
        return False


def test_win32():
    """Test PyWin32 functionality"""
    print("\nTesting PyWin32...")
    try:
        import win32gui
        import win32con
        
        # Test window enumeration
        def callback(hwnd, windows):
            if win32gui.IsWindowVisible(hwnd):
                windows.append(win32gui.GetWindowText(hwnd))
            return True
        
        windows = []
        win32gui.EnumWindows(callback, windows)
        print(f"  ✓ Found {len(windows)} visible windows")
        
        # Check for Roblox
        roblox_found = any('roblox' in w.lower() for w in windows)
        if roblox_found:
            print("  ✓ Roblox window detected!")
        else:
            print("  ⚠ Roblox window not found (make sure Roblox is running)")
        
        return True
    except Exception as e:
        print(f"  ✗ PyWin32 test failed: {e}")
        return False


def test_config():
    """Test configuration file"""
    print("\nTesting configuration...")
    try:
        import json
        import os
        
        config_file = "utd_config.json"
        if os.path.exists(config_file):
            with open(config_file, 'r') as f:
                config = json.load(f)
            print(f"  ✓ Configuration file found")
            print(f"  ✓ Window name: {config.get('window_name', 'Not set')}")
            print(f"  ✓ Placements: {len(config.get('strategy', {}).get('placements', []))}")
            return True
        else:
            print(f"  ⚠ Configuration file not found: {config_file}")
            print("    Run the bot once to create a default config")
            return True
    except Exception as e:
        print(f"  ✗ Config test failed: {e}")
        return False


def main():
    """Run all tests"""
    print("="*60)
    print("Roblox UTD Bot - Dependency Test")
    print("="*60)
    print()
    
    # Test imports
    failed_imports = test_imports()
    
    if failed_imports:
        print("\n" + "="*60)
        print("❌ FAILED - Missing dependencies:")
        for module in failed_imports:
            print(f"  - {module}")
        print("\nInstall missing dependencies with:")
        print("  pip install pyautogui opencv-python numpy keyboard pywin32")
        print("="*60)
        return False
    
    # Test functionality
    tests = [
        test_pyautogui(),
        test_opencv(),
        test_keyboard(),
        test_win32(),
        test_config()
    ]
    
    print("\n" + "="*60)
    if all(tests):
        print("✅ ALL TESTS PASSED!")
        print("\nYour system is ready to run the UTD bot.")
        print("\nNext steps:")
        print("  1. Run: python utd_position_finder.py")
        print("  2. Configure: Edit utd_config.json")
        print("  3. Start bot: python roblox_utd_autofarm.py")
    else:
        print("⚠️ SOME TESTS FAILED")
        print("\nPlease fix the issues above before running the bot.")
    print("="*60)
    
    return all(tests)


if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")
        sys.exit(1)
