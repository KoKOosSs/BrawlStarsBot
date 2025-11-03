#!/bin/bash
# One-line script runner for Python project

case "$1" in
    main|bot|start)
        python3 main.py
        ;;
    cuda|gpu)
        python3 cuda_test.py
        ;;
    detect|detection)
        python3 detection_test.py
        ;;
    hsf|height)
        python3 hsf_finder.py
        ;;
    utd|tower)
        python3 roblox_utd_autofarm.py
        ;;
    utd-start|launcher)
        python3 start_utd_bot.py
        ;;
    utd-pos|positions)
        python3 utd_position_finder.py
        ;;
    utd-test|test-utd)
        python3 utd_test.py
        ;;
    test)
        python3 detection_test.py
        ;;
    *)
        echo "Usage: ./run.sh [command]"
        echo ""
        echo "Available commands:"
        echo "  main, bot, start      - Run main Brawl Stars bot"
        echo "  cuda, gpu             - Test CUDA/GPU availability"
        echo "  detect, detection     - Run detection test"
        echo "  hsf, height           - Run height scale factor finder"
        echo "  utd, tower            - Run Roblox UTD autofarm bot"
        echo "  utd-start, launcher   - Run UTD bot launcher menu"
        echo "  utd-pos, positions    - Run UTD position finder tool"
        echo "  utd-test, test-utd    - Test UTD bot dependencies"
        echo "  test                  - Run detection test"
        echo ""
        echo "Examples:"
        echo "  ./run.sh main         - Start the main bot"
        echo "  ./run.sh utd          - Start UTD autofarm"
        echo "  ./run.sh test         - Run detection test"
        ;;
esac
