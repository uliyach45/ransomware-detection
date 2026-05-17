#!/bin/bash

echo "============================================================"
echo "INSTALLATION VERIFICATION SCRIPT"
echo "============================================================"
echo ""

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Function to check command
check_command() {
    if command -v $1 &> /dev/null; then
        echo -e "${GREEN}✓${NC} $1 is installed"
        $1 --version 2>&1 | head -n 1
    else
        echo -e "${RED}✗${NC} $1 is NOT installed"
        return 1
    fi
    echo ""
}

# Function to check Python library
check_python_lib() {
    if python3 -c "import $1" 2>/dev/null; then
        version=$(python3 -c "import $1; print($1.__version__)" 2>/dev/null || echo "installed")
        echo -e "${GREEN}✓${NC} $1: $version"
    else
        echo -e "${RED}✗${NC} $1 is NOT installed"
        return 1
    fi
}

# Check system commands
echo "=== System Commands ==="
check_command python3
check_command pip3
check_command sqlite3
check_command gcc
check_command make
check_command git

# Check Python libraries
echo "=== Python Libraries ==="
check_python_lib watchdog
check_python_lib flask
check_python_lib psutil
echo ""

# Final summary
echo "============================================================"
echo "VERIFICATION COMPLETE"
echo "============================================================"
