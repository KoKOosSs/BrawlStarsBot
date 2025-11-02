"""
Position Finder Tool for Roblox UTD Bot
This script helps you find the correct coordinates for tower placement

Usage:
1. Run this script
2. Move your mouse to desired tower placement positions
3. Press SPACE to record the position
4. Press ESC to finish and save positions
"""

import pyautogui as py
import keyboard
import json
import time
from datetime import datetime


class PositionFinder:
    def __init__(self):
        self.positions = []
        self.running = True
        
    def get_mouse_position(self):
        """Get current mouse position"""
        return py.position()
    
    def record_position(self):
        """Record current mouse position"""
        x, y = self.get_mouse_position()
        position_data = {
            "x": x,
            "y": y,
            "timestamp": datetime.now().strftime("%H:%M:%S")
        }
        self.positions.append(position_data)
        print(f"✓ Recorded position #{len(self.positions)}: X={x}, Y={y}")
    
    def save_positions(self, filename="utd_positions.json"):
        """Save recorded positions to JSON file"""
        data = {
            "recorded_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "total_positions": len(self.positions),
            "positions": self.positions
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=4)
        
        print(f"\n✓ Saved {len(self.positions)} positions to {filename}")
    
    def display_positions(self):
        """Display all recorded positions"""
        if not self.positions:
            print("\nNo positions recorded yet.")
            return
        
        print("\n" + "="*60)
        print("RECORDED POSITIONS")
        print("="*60)
        for i, pos in enumerate(self.positions, 1):
            print(f"{i}. X={pos['x']}, Y={pos['y']} (at {pos['timestamp']})")
        print("="*60)
    
    def run(self):
        """Main loop for position finder"""
        print("="*60)
        print("UTD Position Finder Tool")
        print("="*60)
        print("\nInstructions:")
        print("1. Open Roblox and join Ultimate Tower Defense")
        print("2. Enter a game or practice mode")
        print("3. Move your mouse to where you want to place towers")
        print("4. Press SPACE to record each position")
        print("5. Press ESC when done to save positions")
        print("\nTip: Record positions in the order you want to place towers")
        print("="*60)
        
        input("\nPress ENTER to start recording positions...")
        
        print("\n🎯 Recording mode active!")
        print("   SPACE = Record position")
        print("   ESC = Finish and save")
        print("   D = Display recorded positions")
        print("   C = Clear all positions")
        print("   U = Undo last position\n")
        
        try:
            while self.running:
                # Record position on SPACE
                if keyboard.is_pressed('space'):
                    self.record_position()
                    time.sleep(0.3)  # Debounce
                
                # Display positions on D
                elif keyboard.is_pressed('d'):
                    self.display_positions()
                    time.sleep(0.3)
                
                # Clear positions on C
                elif keyboard.is_pressed('c'):
                    if self.positions:
                        self.positions.clear()
                        print("✓ Cleared all positions")
                    time.sleep(0.3)
                
                # Undo last position on U
                elif keyboard.is_pressed('u'):
                    if self.positions:
                        removed = self.positions.pop()
                        print(f"✓ Removed position: X={removed['x']}, Y={removed['y']}")
                    time.sleep(0.3)
                
                # Exit on ESC
                elif keyboard.is_pressed('esc'):
                    print("\n🛑 Stopping position recording...")
                    self.running = False
                    break
                
                time.sleep(0.01)
        
        except KeyboardInterrupt:
            print("\n\n⚠️ Interrupted by user")
        
        finally:
            self.display_positions()
            
            if self.positions:
                save = input("\nSave positions to file? (y/n): ").lower()
                if save == 'y':
                    filename = input("Enter filename (default: utd_positions.json): ").strip()
                    if not filename:
                        filename = "utd_positions.json"
                    if not filename.endswith('.json'):
                        filename += '.json'
                    
                    self.save_positions(filename)
                    self.generate_config_snippet()
            else:
                print("\nNo positions to save.")
    
    def generate_config_snippet(self):
        """Generate configuration snippet for the bot"""
        if not self.positions:
            return
        
        print("\n" + "="*60)
        print("CONFIGURATION SNIPPET")
        print("="*60)
        print("\nCopy this into your utd_config.json:\n")
        print('"placements": [')
        
        for i, pos in enumerate(self.positions):
            wave = i * 2  # Example: place every 2 waves
            tower_slot = 1  # Default tower slot
            comma = "," if i < len(self.positions) - 1 else ""
            
            print(f'  {{"wave": {wave}, "tower_slot": {tower_slot}, '
                  f'"position": {{"x": {pos["x"]}, "y": {pos["y"]}}}}}{comma}')
        
        print(']')
        print("\n" + "="*60)
        print("\nNote: Adjust 'wave' and 'tower_slot' values as needed")


def main():
    finder = PositionFinder()
    finder.run()


if __name__ == "__main__":
    main()
