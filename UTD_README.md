# Roblox Ultimate Tower Defense (UTD) Autofarm Bot

A Python automation script for farming in Ultimate Tower Defense on Roblox.

## ⚠️ DISCLAIMER

**USE AT YOUR OWN RISK!** This bot is for educational purposes only. Using automation scripts may violate Roblox's Terms of Service and could result in account penalties or bans. The developers are not responsible for any consequences.

## Features

- ✅ Auto-start games from lobby
- ✅ Auto-place towers based on configurable strategy
- ✅ Auto-upgrade towers at specified waves
- ✅ Auto-collect rewards after game completion
- ✅ Auto-restart and queue for next game
- ✅ Configurable tower placement strategies
- ✅ Pause/Resume functionality
- ✅ Game statistics tracking
- ✅ JSON configuration file support

## Requirements

### System Requirements
- **Operating System**: Windows 10/11
- **Python**: 3.11 or higher
- **Roblox**: Installed and running

### Python Dependencies
```bash
pip install pyautogui opencv-python numpy keyboard pywin32
```

Or install from requirements file:
```bash
pip install -r utd_requirements.txt
```

## Installation

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd <repository-folder>
   ```

2. **Install dependencies**
   ```bash
   pip install pyautogui opencv-python numpy keyboard pywin32
   ```

3. **Configure the bot**
   - Edit `utd_config.json` to customize your farming strategy
   - Adjust tower positions based on your screen resolution
   - Set your preferred tower placement order

## Configuration

### Basic Configuration (`utd_config.json`)

```json
{
  "window_name": "Roblox",
  "placement_delay": 0.5,
  "upgrade_delay": 0.3,
  "game_duration": 300,
  "strategy": {
    "placements": [
      {
        "wave": 0,
        "tower_slot": 1,
        "position": {"x": 400, "y": 300}
      }
    ]
  }
}
```

### Tower Slots
- **Slot 1-6**: Corresponds to your tower inventory slots
- Press keys 1-6 to select towers, or configure UI button positions

### Position Coordinates
- Coordinates are relative to the Roblox window
- Use a tool like MouseInfo to find exact positions
- Test positions manually before running the bot

### Strategy Configuration

**Wave-based Placement:**
```json
{
  "wave": 0,
  "tower_slot": 1,
  "position": {"x": 400, "y": 300}
}
```

**Upgrade Configuration:**
```json
{
  "upgrades": {
    "enabled": true,
    "upgrade_waves": [3, 6, 10, 15, 20]
  }
}
```

## Usage

### Step 1: Prepare Roblox
1. Launch Roblox
2. Join Ultimate Tower Defense
3. Navigate to the lobby
4. Make sure the game is in **windowed mode** or **fullscreen**

### Step 2: Run the Bot
```bash
python roblox_utd_autofarm.py
```

### Step 3: Controls
- **P**: Pause/Resume the bot
- **Q**: Quit the bot
- **Ctrl+C**: Emergency stop

### Step 4: Monitor
- Watch the console for bot status updates
- Check statistics after stopping the bot

## Finding Tower Positions

### Method 1: Using MouseInfo (Recommended)
```bash
pip install mouseinfo
python -m mouseinfo
```
- Hover over desired tower placement locations
- Note the X and Y coordinates
- Add coordinates to `utd_config.json`

### Method 2: Manual Testing
1. Modify the script to print mouse position
2. Click on desired locations in-game
3. Record the coordinates
4. Update configuration file

### Method 3: Screenshot Analysis
1. Take a screenshot of the game map
2. Use an image editor to find pixel coordinates
3. Account for window borders and title bar

## Strategy Examples

### Early Game Farm Strategy
```json
{
  "placements": [
    {"wave": 0, "tower_slot": 1, "position": {"x": 400, "y": 300}},
    {"wave": 0, "tower_slot": 1, "position": {"x": 500, "y": 300}},
    {"wave": 2, "tower_slot": 2, "position": {"x": 450, "y": 250}}
  ]
}
```

### Balanced Strategy
```json
{
  "placements": [
    {"wave": 0, "tower_slot": 1, "position": {"x": 400, "y": 300}},
    {"wave": 1, "tower_slot": 2, "position": {"x": 450, "y": 250}},
    {"wave": 3, "tower_slot": 1, "position": {"x": 500, "y": 300}},
    {"wave": 5, "tower_slot": 3, "position": {"x": 450, "y": 350}}
  ]
}
```

### Late Game Strategy
```json
{
  "placements": [
    {"wave": 0, "tower_slot": 1, "position": {"x": 400, "y": 300}},
    {"wave": 0, "tower_slot": 1, "position": {"x": 500, "y": 300}},
    {"wave": 5, "tower_slot": 4, "position": {"x": 450, "y": 250}},
    {"wave": 10, "tower_slot": 5, "position": {"x": 400, "y": 350}}
  ]
}
```

## Troubleshooting

### Bot doesn't find Roblox window
- Make sure Roblox is running
- Check that the window title contains "Roblox"
- Try changing `window_name` in config

### Towers placed in wrong positions
- Verify coordinates using MouseInfo
- Account for window borders and title bar
- Test positions manually first
- Adjust for your screen resolution

### Bot clicks too fast/slow
- Adjust `placement_delay` in config
- Increase delays if actions are missed
- Decrease for faster execution

### Game doesn't start
- Ensure you're in the lobby
- Check that UI buttons are visible
- Adjust click positions for your resolution

### Bot stops unexpectedly
- Check console for error messages
- Verify all dependencies are installed
- Make sure Roblox window stays focused

## Advanced Features

### Custom Detection (Future Enhancement)
```python
# Add template images for button detection
self.click_button("Play", "templates/play_button.png")
```

### Multi-Map Support
```json
{
  "maps": {
    "crossroads": {
      "placements": [...]
    },
    "desert": {
      "placements": [...]
    }
  }
}
```

### Wave Detection
```python
# Implement OCR to detect current wave
# Adjust strategy based on wave number
```

## Safety Features

- **Max Games Limit**: Stop after X games
- **Max Runtime**: Stop after X hours
- **Pause on Error**: Pause if unexpected state detected
- **Manual Override**: Press Q to stop anytime

## Performance Tips

1. **Close unnecessary programs** to reduce lag
2. **Use windowed mode** for better window detection
3. **Disable Roblox graphics** for faster performance
4. **Run on dedicated machine** for 24/7 farming
5. **Monitor resource usage** to prevent overheating

## Known Limitations

- Requires Windows OS (uses win32gui)
- No automatic map selection
- Basic game state detection
- Manual position configuration required
- No anti-detection measures

## Future Improvements

- [ ] Automatic map selection
- [ ] OCR for wave detection
- [ ] Image recognition for game states
- [ ] Multi-account support
- [ ] Web dashboard for monitoring
- [ ] Machine learning for optimal strategies
- [ ] Cross-platform support (Linux, Mac)

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is for educational purposes only. Use at your own risk.

## Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing issues for solutions
- Read the troubleshooting section

## Credits

Inspired by automation projects and game botting communities.

---

**Remember**: Always follow Roblox's Terms of Service and use automation responsibly!
