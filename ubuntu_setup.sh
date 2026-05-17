#!/bin/bash

# Ransomware Detection System - Ubuntu Complete Setup Script
# Run this on a fresh Ubuntu installation

echo "============================================================"
echo "RANSOMWARE DETECTION SYSTEM - Ubuntu Setup"
echo "============================================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${YELLOW}Starting Ubuntu environment setup...${NC}"
echo ""

# Step 1: System Update
echo -e "${GREEN}[1/8] Updating system packages...${NC}"
sudo apt update
sudo apt upgrade -y
echo "✓ System updated"
echo ""

# Step 2: Python3 and pip
echo -e "${GREEN}[2/8] Installing Python3 and pip...${NC}"
sudo apt install python3 python3-pip -y
echo "✓ Python3 installed: $(python3 --version)"
echo "✓ pip3 installed: $(pip3 --version)"
echo ""

# Step 3: SQLite
echo -e "${GREEN}[3/8] Installing SQLite...${NC}"
sudo apt install sqlite3 -y
echo "✓ SQLite installed: $(sqlite3 --version)"
echo ""

# Step 4: Development Tools
echo -e "${GREEN}[4/8] Installing development tools...${NC}"
sudo apt install build-essential python3-dev -y
echo "✓ Build tools installed"
echo ""

# Step 5: Virtual Environment Support
echo -e "${GREEN}[5/8] Installing virtual environment support...${NC}"
sudo apt install python3-venv -y
echo "✓ Virtual environment support installed"
echo ""

# Step 6: Git (Optional)
echo -e "${GREEN}[6/8] Installing Git...${NC}"
sudo apt install git -y
echo "✓ Git installed: $(git --version)"
echo ""

# Step 7: Useful Tools
echo -e "${GREEN}[7/8] Installing additional tools...${NC}"
sudo apt install nano vim tree net-tools curl -y
echo "✓ Additional tools installed"
echo ""

# Step 8: Python Libraries
echo -e "${GREEN}[8/8] Installing Python libraries...${NC}"
pip3 install watchdog --break-system-packages
pip3 install flask --break-system-packages
pip3 install flask-cors --break-system-packages
pip3 install mysql-connector-python --break-system-packages
pip3 install python-dotenv --break-system-packages
pip3 install psutil --break-system-packages
echo "✓ All Python libraries installed"
echo ""

# Verification
echo "============================================================"
echo "INSTALLATION VERIFICATION"
echo "============================================================"
echo ""
echo "✓ Python: $(python3 --version)"
echo "✓ pip: $(pip3 --version)"
echo "✓ SQLite: $(sqlite3 --version)"
echo "✓ Git: $(git --version)"
echo ""

# Check Python libraries
echo "Checking Python libraries..."
python3 -c "import watchdog; print('✓ watchdog:', watchdog.__version__)" 2>/dev/null || echo "✗ watchdog not found"
python3 -c "import flask; print('✓ flask:', flask.__version__)" 2>/dev/null || echo "✗ flask not found"
python3 -c "import mysql.connector; print('✓ mysql-connector-python: installed')" 2>/dev/null || echo "✗ mysql-connector-python not found"
echo ""

echo "============================================================"
echo "SETUP COMPLETE!"
echo "============================================================"
echo ""
echo "Next Steps:"
echo "1. Download/Extract the ransomware_detection_system folder"
echo "2. cd ransomware_detection_system"
echo "3. python3 database/init_database.py"
echo "4. ./start.sh"
echo ""
echo "Or run the automatic project setup:"
echo "bash project_setup.sh"
echo ""
