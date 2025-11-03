# Makefile for Python Bot Scripts
# Usage: make [target]

.PHONY: help main bot cuda detect hsf utd utd-start utd-pos utd-test test install clean

# Default target
help:
	@echo "======================================================================"
	@echo "Python Bot Scripts - Makefile"
	@echo "======================================================================"
	@echo ""
	@echo "Usage: make [target]"
	@echo ""
	@echo "Brawl Stars Bot:"
	@echo "  make main          - Run main Brawl Stars bot"
	@echo "  make bot           - Run main Brawl Stars bot (alias)"
	@echo "  make detect        - Run detection test"
	@echo "  make hsf           - Run height scale factor finder"
	@echo "  make cuda          - Test CUDA/GPU availability"
	@echo ""
	@echo "Roblox UTD Bot:"
	@echo "  make utd           - Run Roblox UTD autofarm bot"
	@echo "  make utd-start     - Run UTD bot launcher menu"
	@echo "  make utd-pos       - Run UTD position finder tool"
	@echo "  make utd-test      - Test UTD bot dependencies"
	@echo ""
	@echo "Utilities:"
	@echo "  make install       - Install Python dependencies"
	@echo "  make install-utd   - Install UTD bot dependencies"
	@echo "  make test          - Run detection test"
	@echo "  make clean         - Clean up temporary files"
	@echo "======================================================================"

# Brawl Stars Bot targets
main:
	@python3 main.py

bot: main

start: main

cuda:
	@python3 cuda_test.py

gpu: cuda

detect:
	@python3 detection_test.py

detection: detect

test: detect

hsf:
	@python3 hsf_finder.py

height: hsf

# Roblox UTD Bot targets
utd:
	@python3 roblox_utd_autofarm.py

tower: utd

utd-start:
	@python3 start_utd_bot.py

launcher: utd-start

utd-pos:
	@python3 utd_position_finder.py

positions: utd-pos

utd-test:
	@python3 utd_test.py

test-utd: utd-test

# Utility targets
install:
	@echo "Installing Brawl Stars bot dependencies..."
	@pip install -r requirements.txt

install-utd:
	@echo "Installing UTD bot dependencies..."
	@pip install -r utd_requirements.txt

install-all: install install-utd

clean:
	@echo "Cleaning up temporary files..."
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name "*.pyc" -delete 2>/dev/null || true
	@find . -type f -name "*.pyo" -delete 2>/dev/null || true
	@find . -type f -name ".DS_Store" -delete 2>/dev/null || true
	@echo "Clean complete!"
