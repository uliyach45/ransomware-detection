# 🐧 Ubuntu Installation Guide - COMPLETE

## پورا Ubuntu Setup - مکمل گائیڈ

---

## 📋 Quick Reference Card

| What | Command | Time |
|------|---------|------|
| System Update | `sudo apt update && sudo apt upgrade -y` | 5-10 min |
| Python | `sudo apt install python3 python3-pip -y` | 2-3 min |
| SQLite | `sudo apt install sqlite3 -y` | 1 min |
| Dev Tools | `sudo apt install build-essential python3-dev -y` | 3-5 min |
| Virtual Env | `sudo apt install python3-venv -y` | 1 min |
| Utilities | `sudo apt install nano vim tree net-tools curl -y` | 2 min |
| Python Libs | See detailed commands below | 2-3 min |

**Total Time: 15-20 minutes**

---

## 🚀 ONE-COMMAND SETUP (Easiest Way!)

Pura setup ek script se:

```bash
# Download the setup script
cd ~
wget https://raw.githubusercontent.com/.../ubuntu_setup.sh

# OR if you have the project folder:
cd ransomware_detection_system
chmod +x ubuntu_setup.sh
./ubuntu_setup.sh
```

Bas! Script sab kuch automatically install kar degi.

---

## 📝 Manual Step-by-Step (If you want control)

### STEP 1: System Update
```bash
sudo apt update
sudo apt upgrade -y
```

### STEP 2: Python & pip
```bash
sudo apt install python3 python3-pip -y

# Verify
python3 --version
pip3 --version
```

### STEP 3: SQLite
```bash
sudo apt install sqlite3 -y

# Verify
sqlite3 --version
```

### STEP 4: Development Tools
```bash
sudo apt install build-essential python3-dev -y

# Verify
gcc --version
```

### STEP 5: Virtual Environment Support
```bash
sudo apt install python3-venv -y
```

### STEP 6: Python Libraries (IMPORTANT!)
```bash
# Install all required libraries
pip3 install watchdog --break-system-packages
pip3 install flask --break-system-packages
pip3 install flask-cors --break-system-packages
pip3 install mysql-connector-python --break-system-packages
pip3 install python-dotenv --break-system-packages
pip3 install psutil --break-system-packages

# Verify all installations
python3 -c "import watchdog, flask, mysql.connector, dotenv, psutil; print('✓ All libraries OK!')"
```

### STEP 7: Additional Useful Tools
```bash
sudo apt install nano vim tree net-tools curl git -y
```

---

## ✅ Verification Commands

Run these to verify everything is installed:

```bash
# Quick verification
python3 --version && \
pip3 --version && \
sqlite3 --version && \
gcc --version && \
git --version && \
echo "✓ All core tools installed!"

# Python libraries verification
python3 << 'EOF'
import sys
try:
    import watchdog
    import flask
    import mysql.connector
    import dotenv
    import psutil
    print("✓ All Python libraries installed successfully!")
    print("✓ watchdog:", watchdog.__version__)
    print("✓ flask:", flask.__version__)
except ImportError as e:
    print("✗ Missing library:", e)
    sys.exit(1)
EOF
```

**OR use the verification script:**

```bash
cd ransomware_detection_system
./verify_installation.sh
```

---

## 🐛 Common Issues & Solutions

### Issue 1: "sudo: command not found"
```bash
# You're not on Ubuntu or using root account
# Switch to user with sudo access
su - username
```

### Issue 2: "E: Could not get lock /var/lib/dpkg/lock"
```bash
# Another apt process is running, wait or:
sudo rm /var/lib/dpkg/lock-frontend
sudo rm /var/lib/dpkg/lock
sudo dpkg --configure -a
sudo apt update
```

### Issue 3: "pip3: command not found"
```bash
# pip3 not installed properly
sudo apt install python3-pip --reinstall
```

### Issue 4: "Permission denied" for pip install
```bash
# Use --break-system-packages flag
pip3 install package_name --break-system-packages

# OR use virtual environment
python3 -m venv myenv
source myenv/bin/activate
pip install package_name
```

### Issue 5: Python library import fails
```bash
# Check if installed
pip3 list | grep library_name

# Reinstall
pip3 uninstall library_name
pip3 install library_name --break-system-packages
```

### Issue 6: "Unable to locate package"
```bash
# Update package lists first
sudo apt update
sudo apt install package_name
```

---

## 📊 Disk Space Requirements

| Component | Space Needed |
|-----------|--------------|
| System Updates | 100-200 MB |
| Python3 | ~100 MB |
| SQLite | ~5 MB |
| Development Tools | ~150 MB |
| Python Libraries | ~20 MB |
| Additional Tools | ~50 MB |
| **Total** | **~500 MB** |

---

## 🎯 After Installation - Next Steps

```bash
# 1. Download/extract project folder
cd ~/Downloads
# Extract ransomware_detection_system folder

# 2. Navigate to project
cd ransomware_detection_system

# 3. Initialize database
python3 database/init_database.py

# 4. Start the system
./start.sh

# OR manually:
# Terminal 1: File monitoring
python3 monitoring_agent/file_monitor.py

# Terminal 2: Dashboard
python3 dashboard/app.py

# Terminal 3: Tests
python3 tests/test_ransomware.py
```

---

## 📚 Command Reference

### Package Management
```bash
# Update package list
sudo apt update

# Upgrade packages
sudo apt upgrade -y

# Install package
sudo apt install package_name -y

# Remove package
sudo apt remove package_name

# Search for package
apt search package_name

# Show package info
apt show package_name
```

### Python/pip
```bash
# Install Python package
pip3 install package_name

# Install with system override
pip3 install package_name --break-system-packages

# List installed packages
pip3 list

# Show package details
pip3 show package_name

# Uninstall package
pip3 uninstall package_name

# Install from requirements
pip3 install -r requirements.txt --break-system-packages
```

### System Info
```bash
# Ubuntu version
lsb_release -a

# Python version
python3 --version

# Check available disk space
df -h

# Check RAM usage
free -h

# System info
uname -a
```

---

## 💾 Installation Logs

Installation logs save hote hain here:
```bash
# APT logs
/var/log/apt/history.log
/var/log/apt/term.log

# View recent installations
grep "install" /var/log/apt/history.log | tail -20
```

---

## 🔄 Cleanup (If needed later)

```bash
# Remove unused packages
sudo apt autoremove -y

# Clean package cache
sudo apt autoclean

# Remove specific package
sudo apt remove package_name
sudo apt autoremove
```

---

## ✨ Summary Checklist

After installation, you should have:

- [ ] Ubuntu system updated
- [ ] Python 3.8+ installed
- [ ] pip3 working
- [ ] SQLite installed
- [ ] GCC compiler installed
- [ ] Git installed
- [ ] watchdog library installed
- [ ] flask library installed
- [ ] mysql-connector-python installed
- [ ] All other dependencies installed
- [ ] Verification script runs successfully

---

## 🎓 Useful Ubuntu Commands for Beginners

```bash
# File operations
ls          # List files
cd folder   # Change directory
pwd         # Show current directory
mkdir name  # Create directory
rm file     # Remove file
cp src dst  # Copy file
mv src dst  # Move/rename file

# Text viewing
cat file    # View file
less file   # View file (scrollable)
head file   # First 10 lines
tail file   # Last 10 lines
nano file   # Edit file

# Permissions
chmod +x file       # Make executable
chmod 755 file      # Full permissions
sudo command        # Run as admin

# Process management
ps aux              # Show processes
kill PID            # Kill process
killall name        # Kill by name
Ctrl+C              # Stop current command
Ctrl+Z              # Suspend command
bg                  # Resume in background
```

---

**Installation Date:** May 16, 2026  
**Status:** ✅ READY FOR PROJECT SETUP  

---
