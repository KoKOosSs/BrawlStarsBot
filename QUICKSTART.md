# Quick Start Guide - Roblox UTD Autofarm Bot

## 🚀 Quick Setup (5 Minutes)

### Step 1: Install Python Dependencies
```bash
pip install pyautogui opencv-python numpy keyboard pywin32
```

### Step 2: Find Tower Positions
```bash
python utd_position_finder.py
```
- Open Roblox UTD
- Move mouse to tower placement spots
- Press SPACE to record each position
- Press ESC when done

### Step 3: Configure Strategy
Edit `utd_config.json` with your recorded positions:
```json
{
  "strategy": {
    "placements": [
      {"wave": 0, "tower_slot": 1, "position": {"x": 400, "y": 300}},
      {"wave": 2, "tower_slot": 2, "position": {"x": 500, "y": 300}}
    ]
  }
}
```

### Step 4: Run the Bot
```bash
python roblox_utd_autofarm.py
```

## 🎮 Basic Usage

1. **Start Roblox** and join Ultimate Tower Defense
2. **Go to lobby** (don't start a game yet)
3. **Run the bot** with `python roblox_utd_autofarm.py`
4. **Press P** to pause/resume
5. **Press Q** to quit

## ⚙️ Essential Configuration

### Tower Slots
- Slot 1-6 = Your tower inventory
- Configure which towers to use in each slot

### Timing
```json
{
  "placement_delay": 0.5,    // Wait 0.5s between placements
  "upgrade_delay": 0.3,      // Wait 0.3s between upgrades
  "game_duration": 300       // Expected game length (seconds)
}
```

### Strategy
```json
{
  "wave": 0,           // Place at wave 0 (start)
  "tower_slot": 1,     // Use tower from slot 1
  "position": {
    "x": 400,          // X coordinate
    "y": 300           // Y coordinate
  }
}
```

## 📊 Example Strategies

### Beginner Strategy (Easy Maps)
```json
{
  "placements": [
    {"wave": 0, "tower_slot": 1, "position": {"x": 400, "y": 300}},
    {"wave": 0, "tower_slot": 1, "position": {"x": 500, "y": 300}}
  ]
}
```

### Intermediate Strategy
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

### Advanced Strategy (Hard Maps)
```json
{
  "placements": [
    {"wave": 0, "tower_slot": 1, "position": {"x": 400, "y": 300}},
    {"wave": 0, "tower_slot": 1, "position": {"x": 500, "y": 300}},
    {"wave": 2, "tower_slot": 2, "position": {"x": 450, "y": 250}},
    {"wave": 5, "tower_slot": 1, "position": {"x": 400, "y": 350}},
    {"wave": 8, "tower_slot": 3, "position": {"x": 500, "y": 350}},
    {"wave": 10, "tower_slot": 4, "position": {"x": 350, "y": 300}}
  ]
}
```

## 🔧 Troubleshooting

### Problem: Bot can't find Roblox window
**Solution**: Make sure Roblox is running and the window title contains "Roblox"

### Problem: Towers placed in wrong spots
**Solution**: 
1. Run `utd_position_finder.py` again
2. Record positions more carefully
3. Make sure Roblox window is in the same position

### Problem: Bot clicks too fast
**Solution**: Increase delays in config:
```json
{
  "placement_delay": 1.0,
  "upgrade_delay": 0.5
}
```

### Problem: Game doesn't start
**Solution**:
1. Make sure you're in the lobby
2. Adjust the click positions for Play button
3. Check your screen resolution

## 💡 Pro Tips

1. **Test positions manually first** - Click where the bot will click
2. **Start with simple strategies** - Add complexity gradually
3. **Monitor first few games** - Make sure everything works
4. **Use windowed mode** - Easier for the bot to find window
5. **Close other programs** - Reduce lag and improve performance

## 📝 Common Coordinates (1920x1080)

These are approximate - adjust for your setup:

```json
{
  "play_button": {"x": 960, "y": 900},
  "ready_button": {"x": 960, "y": 850},
  "center_map": {"x": 960, "y": 540},
  "tower_slots": {
    "slot_1": {"x": 100, "y": 950},
    "slot_2": {"x": 200, "y": 950},
    "slot_3": {"x": 300, "y": 950},
    "slot_4": {"x": 400, "y": 950},
    "slot_5": {"x": 500, "y": 950},
    "slot_6": {"x": 600, "y": 950}
  }
}
```

## ⚠️ Important Notes

- **Use at your own risk** - May violate Roblox TOS
- **Don't leave unattended** - Monitor the bot
- **Start with short sessions** - Test thoroughly first
- **Backup your account** - In case of issues
- **Be responsible** - Don't ruin the game for others

## 🆘 Need Help?

1. Read the full README: `UTD_README.md`
2. Check configuration: `utd_config.json`
3. Test positions: `python utd_position_finder.py`
4. Review console output for errors

## 📚 Next Steps

1. ✅ Get basic bot working
2. ✅ Optimize tower placement
3. ✅ Add upgrade strategy
4. ✅ Test on different maps
5. ✅ Fine-tune timing
6. ✅ Monitor statistics

---

**Happy Farming! 🎮**
