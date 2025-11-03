#!/bin/bash
# Bash aliases for one-line script execution
# Usage: source aliases.sh

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Brawl Stars Bot aliases
alias bot="cd '$SCRIPT_DIR' && python3 main.py"
alias brawl="cd '$SCRIPT_DIR' && python3 main.py"
alias detect="cd '$SCRIPT_DIR' && python3 detection_test.py"
alias hsf="cd '$SCRIPT_DIR' && python3 hsf_finder.py"
alias cuda="cd '$SCRIPT_DIR' && python3 cuda_test.py"

# Roblox UTD Bot aliases
alias utd="cd '$SCRIPT_DIR' && python3 roblox_utd_autofarm.py"
alias utd-start="cd '$SCRIPT_DIR' && python3 start_utd_bot.py"
alias utd-pos="cd '$SCRIPT_DIR' && python3 utd_position_finder.py"
alias utd-test="cd '$SCRIPT_DIR' && python3 utd_test.py"

# Utility aliases
alias bot-install="cd '$SCRIPT_DIR' && pip install -r requirements.txt"
alias utd-install="cd '$SCRIPT_DIR' && pip install -r utd_requirements.txt"
alias bot-clean="cd '$SCRIPT_DIR' && find . -type d -name '__pycache__' -exec rm -rf {} + 2>/dev/null; find . -type f -name '*.pyc' -delete 2>/dev/null"

echo "✓ Bot aliases loaded!"
echo ""
echo "Available commands:"
echo "  bot, brawl     - Run Brawl Stars bot"
echo "  detect         - Run detection test"
echo "  hsf            - Run height scale factor finder"
echo "  cuda           - Test CUDA/GPU"
echo "  utd            - Run UTD autofarm"
echo "  utd-start      - Run UTD launcher"
echo "  utd-pos        - Run position finder"
echo "  utd-test       - Test UTD dependencies"
echo ""
echo "To use these aliases, run: source aliases.sh"
