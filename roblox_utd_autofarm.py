"""
Roblox Ultimate Tower Defense (UTD) Autofarm Script
This script automates farming in Ultimate Tower Defense on Roblox

Features:
- Auto-start games
- Auto-place towers
- Auto-upgrade towers
- Auto-collect rewards
- Auto-replay matches

Requirements:
- Python 3.11+
- PyAutoGUI for automation
- OpenCV for screen detection
- Roblox running in windowed mode or fullscreen
"""

import pyautogui as py
import cv2 as cv
import numpy as np
from time import sleep, time
import keyboard
import win32gui
import win32con
from enum import Enum
from threading import Thread, Lock
import json
import os


class BotState(Enum):
    """Bot states for the autofarm"""
    IDLE = 0
    LOBBY = 1
    SELECTING_MAP = 2
    IN_GAME = 3
    PLACING_TOWERS = 4
    UPGRADING = 5
    WAITING = 6
    COLLECTING_REWARDS = 7
    RESTARTING = 8


class RobloxUTDBot:
    """Main bot class for Ultimate Tower Defense automation"""
    
    def __init__(self, window_name="Roblox"):
        self.window_name = window_name
        self.state = BotState.IDLE
        self.running = False
        self.paused = False
        self.lock = Lock()
        
        # Window properties
        self.hwnd = None
        self.window_rect = None
        
        # Tower placement configuration
        self.tower_slots = []
        self.placement_positions = []
        self.current_wave = 0
        
        # Timing configuration
        self.placement_delay = 0.5
        self.upgrade_delay = 0.3
        self.check_interval = 1.0
        
        # Statistics
        self.games_completed = 0
        self.total_runtime = 0
        self.start_time = None
        
        print("[UTD Bot] Initialized")
    
    def find_roblox_window(self):
        """Find and focus the Roblox window"""
        def callback(hwnd, windows):
            if win32gui.IsWindowVisible(hwnd):
                title = win32gui.GetWindowText(hwnd)
                if self.window_name.lower() in title.lower():
                    windows.append(hwnd)
            return True
        
        windows = []
        win32gui.EnumWindows(callback, windows)
        
        if windows:
            self.hwnd = windows[0]
            # Bring window to foreground
            win32gui.ShowWindow(self.hwnd, win32con.SW_RESTORE)
            win32gui.SetForegroundWindow(self.hwnd)
            
            # Get window dimensions
            rect = win32gui.GetWindowRect(self.hwnd)
            self.window_rect = {
                'left': rect[0],
                'top': rect[1],
                'width': rect[2] - rect[0],
                'height': rect[3] - rect[1]
            }
            print(f"[UTD Bot] Found Roblox window: {self.window_rect}")
            return True
        else:
            print("[UTD Bot] Roblox window not found!")
            return False
    
    def capture_screen(self):
        """Capture the Roblox window"""
        if not self.window_rect:
            return None
        
        screenshot = py.screenshot(region=(
            self.window_rect['left'],
            self.window_rect['top'],
            self.window_rect['width'],
            self.window_rect['height']
        ))
        return cv.cvtColor(np.array(screenshot), cv.COLOR_RGB2BGR)
    
    def find_button(self, template_path, threshold=0.8):
        """Find a button on screen using template matching"""
        if not os.path.exists(template_path):
            return None
        
        screen = self.capture_screen()
        if screen is None:
            return None
        
        template = cv.imread(template_path)
        result = cv.matchTemplate(screen, template, cv.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv.minMaxLoc(result)
        
        if max_val >= threshold:
            h, w = template.shape[:2]
            center_x = max_loc[0] + w // 2 + self.window_rect['left']
            center_y = max_loc[1] + h // 2 + self.window_rect['top']
            return (center_x, center_y)
        
        return None
    
    def click_at(self, x, y, clicks=1, interval=0.1):
        """Click at specific coordinates"""
        py.click(x, y, clicks=clicks, interval=interval)
        sleep(0.1)
    
    def click_button(self, button_name, template_path=None):
        """Click a button by finding it on screen"""
        if template_path:
            pos = self.find_button(template_path)
            if pos:
                self.click_at(pos[0], pos[1])
                print(f"[UTD Bot] Clicked {button_name}")
                return True
        return False
    
    def start_game(self):
        """Start a new game from lobby"""
        print("[UTD Bot] Starting new game...")
        self.state = BotState.SELECTING_MAP
        
        # Click play button (adjust coordinates based on your screen)
        center_x = self.window_rect['left'] + self.window_rect['width'] // 2
        center_y = self.window_rect['top'] + self.window_rect['height'] // 2
        
        # Click Play button (usually at bottom center)
        play_x = center_x
        play_y = self.window_rect['top'] + int(self.window_rect['height'] * 0.85)
        self.click_at(play_x, play_y)
        sleep(1)
        
        # Select first map/mode
        self.click_at(center_x, center_y)
        sleep(0.5)
        
        # Click start/ready button
        self.click_at(play_x, play_y)
        sleep(2)
        
        self.state = BotState.IN_GAME
        print("[UTD Bot] Game started")
    
    def place_tower(self, tower_slot, position):
        """Place a tower at specified position"""
        # Click tower slot (1-6 keys or UI buttons)
        if isinstance(tower_slot, int) and 1 <= tower_slot <= 6:
            py.press(str(tower_slot))
            sleep(self.placement_delay)
        
        # Click placement position
        pos_x = self.window_rect['left'] + position[0]
        pos_y = self.window_rect['top'] + position[1]
        self.click_at(pos_x, pos_y)
        sleep(self.placement_delay)
        
        print(f"[UTD Bot] Placed tower {tower_slot} at {position}")
    
    def upgrade_tower(self, position):
        """Upgrade a tower at specified position"""
        pos_x = self.window_rect['left'] + position[0]
        pos_y = self.window_rect['top'] + position[1]
        
        # Click tower
        self.click_at(pos_x, pos_y)
        sleep(0.2)
        
        # Press upgrade key (usually U or click upgrade button)
        py.press('u')
        sleep(self.upgrade_delay)
        
        print(f"[UTD Bot] Upgraded tower at {position}")
    
    def execute_strategy(self):
        """Execute the farming strategy"""
        print("[UTD Bot] Executing strategy...")
        self.state = BotState.PLACING_TOWERS
        
        # Define your tower placement strategy here
        # Example strategy:
        strategy = [
            # (wave, tower_slot, position_x, position_y)
            (0, 1, 400, 300),  # Place first tower
            (0, 1, 500, 300),  # Place second tower
            (2, 2, 450, 250),  # Place support tower
            (5, 1, 400, 350),  # Place third DPS tower
        ]
        
        for wave, slot, x, y in strategy:
            if self.current_wave >= wave:
                self.place_tower(slot, (x, y))
                self.placement_positions.append((x, y))
        
        # Upgrade towers periodically
        self.state = BotState.UPGRADING
        sleep(5)
        
        for pos in self.placement_positions:
            self.upgrade_tower(pos)
            sleep(1)
        
        self.state = BotState.WAITING
        print("[UTD Bot] Strategy executed, waiting for game to finish...")
    
    def check_game_state(self):
        """Check current game state"""
        # This would use image recognition to detect:
        # - Victory/Defeat screen
        # - Reward collection screen
        # - Lobby screen
        # For now, we'll use simple timing
        pass
    
    def collect_rewards(self):
        """Collect rewards after game completion"""
        print("[UTD Bot] Collecting rewards...")
        self.state = BotState.COLLECTING_REWARDS
        
        center_x = self.window_rect['left'] + self.window_rect['width'] // 2
        center_y = self.window_rect['top'] + self.window_rect['height'] // 2
        
        # Click through reward screens
        for _ in range(5):
            self.click_at(center_x, center_y)
            sleep(0.5)
        
        self.games_completed += 1
        print(f"[UTD Bot] Games completed: {self.games_completed}")
    
    def restart_game(self):
        """Restart and queue for next game"""
        print("[UTD Bot] Restarting...")
        self.state = BotState.RESTARTING
        
        # Reset variables
        self.placement_positions = []
        self.current_wave = 0
        
        sleep(2)
        self.state = BotState.LOBBY
        self.start_game()
    
    def run(self):
        """Main bot loop"""
        print("[UTD Bot] Starting bot...")
        
        if not self.find_roblox_window():
            print("[UTD Bot] Failed to find Roblox window. Please start Roblox first.")
            return
        
        self.running = True
        self.start_time = time()
        
        print("[UTD Bot] Bot is running! Press 'P' to pause/resume, 'Q' to quit.")
        
        try:
            while self.running:
                if self.paused:
                    sleep(0.5)
                    continue
                
                if self.state == BotState.IDLE or self.state == BotState.LOBBY:
                    self.start_game()
                    sleep(5)  # Wait for game to load
                
                elif self.state == BotState.IN_GAME:
                    self.execute_strategy()
                    # Wait for game to complete (adjust timing based on map)
                    sleep(300)  # 5 minutes default
                    self.collect_rewards()
                    self.restart_game()
                
                elif self.state == BotState.WAITING:
                    sleep(self.check_interval)
                
                # Check for pause/quit
                if keyboard.is_pressed('p'):
                    self.paused = not self.paused
                    status = "paused" if self.paused else "resumed"
                    print(f"[UTD Bot] Bot {status}")
                    sleep(0.5)
                
                if keyboard.is_pressed('q'):
                    print("[UTD Bot] Stopping bot...")
                    self.running = False
                    break
        
        except KeyboardInterrupt:
            print("\n[UTD Bot] Bot interrupted by user")
        
        finally:
            self.stop()
    
    def stop(self):
        """Stop the bot"""
        self.running = False
        self.total_runtime = time() - self.start_time if self.start_time else 0
        
        print("\n" + "="*50)
        print("[UTD Bot] Bot Statistics:")
        print(f"  Games Completed: {self.games_completed}")
        print(f"  Total Runtime: {self.total_runtime/60:.2f} minutes")
        if self.games_completed > 0:
            print(f"  Avg Time per Game: {self.total_runtime/self.games_completed/60:.2f} minutes")
        print("="*50)


def load_config(config_file="utd_config.json"):
    """Load bot configuration from JSON file"""
    if os.path.exists(config_file):
        with open(config_file, 'r') as f:
            return json.load(f)
    else:
        # Create default config
        default_config = {
            "window_name": "Roblox",
            "placement_delay": 0.5,
            "upgrade_delay": 0.3,
            "game_duration": 300,
            "strategy": [
                {"wave": 0, "tower": 1, "x": 400, "y": 300},
                {"wave": 0, "tower": 1, "x": 500, "y": 300},
                {"wave": 2, "tower": 2, "x": 450, "y": 250}
            ]
        }
        with open(config_file, 'w') as f:
            json.dump(default_config, f, indent=4)
        print(f"[UTD Bot] Created default config file: {config_file}")
        return default_config


def main():
    """Main entry point"""
    print("="*50)
    print("Roblox Ultimate Tower Defense Autofarm Bot")
    print("="*50)
    print("\nIMPORTANT:")
    print("1. Make sure Roblox is running")
    print("2. Join Ultimate Tower Defense")
    print("3. Stay in the lobby")
    print("4. Run this script")
    print("\nControls:")
    print("  P - Pause/Resume bot")
    print("  Q - Quit bot")
    print("\nNote: Adjust tower positions and strategy in the code")
    print("      or create a utd_config.json file")
    print("="*50)
    
    input("\nPress Enter to start the bot...")
    
    # Load configuration
    config = load_config()
    
    # Create and run bot
    bot = RobloxUTDBot(window_name=config.get("window_name", "Roblox"))
    bot.placement_delay = config.get("placement_delay", 0.5)
    bot.upgrade_delay = config.get("upgrade_delay", 0.3)
    
    bot.run()


if __name__ == "__main__":
    main()
