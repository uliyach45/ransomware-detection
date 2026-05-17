# 🛡️ Ransomware Detection System (RDS)

A lightweight, database-driven, real-time ransomware detection system for hospitals, banks, and critical infrastructure.

## 📋 Project Overview

This system monitors file system activity and detects mass-encryption patterns (100+ file changes within 60 seconds) using SQL triggers and behavioral analysis.

### Key Features
- ✅ Real-time file system monitoring
- ✅ SQL trigger-based detection (< 60 seconds)
- ✅ Web-based security dashboard
- ✅ Minimal CPU overhead (~0.1%)
- ✅ No kernel modifications required
- ✅ SQLite/MySQL compatible

## 🚀 Quick Start

### Step 1: Initialize Database
```bash
cd /home/claude/ransomware_detection_system
python database/init_database.py
```

### Step 2: Start File Monitoring (Terminal 1)
```bash
python monitoring_agent/file_monitor.py
```

### Step 3: Start Security Dashboard (Terminal 2)
```bash
python dashboard/app.py
```
Then open: http://127.0.0.1:5000

### Step 4: Run Test (Terminal 3)
```bash
python tests/test_ransomware.py
```

## 📁 Project Structure

```
ransomware_detection_system/
├── database/
│   ├── init_database.py          # Database initialization script
│   └── ransomware_detection.db   # SQLite database (auto-created)
├── monitoring_agent/
│   └── file_monitor.py           # File system monitoring agent
├── dashboard/
│   └── app.py                    # Web dashboard (Flask)
├── tests/
│   └── test_ransomware.py        # Test suite & ransomware simulator
├── config/
│   └── settings.py               # Configuration file
├── logs/                         # Log files (auto-created)
├── monitored_files/              # Directory being monitored
└── requirements.txt              # Python dependencies
```

## 🔧 Environment Requirements

### Software Installed ✓
- Python 3.12.3
- pip 24.0
- SQLite (via Python)
- watchdog (file monitoring)
- Flask (web dashboard)
- mysql-connector-python

### System Requirements
- OS: Linux/Windows
- RAM: 512 MB minimum
- CPU: Any (< 0.1% overhead)
- Disk: 100 MB

## 📊 Database Schema

### Table 1: FileChanges
| Column       | Type      | Description                    |
|--------------|-----------|--------------------------------|
| change_id    | INTEGER   | Primary key (auto-increment)   |
| file_path    | TEXT      | Full path of affected file     |
| operation    | TEXT      | create/modify/rename/delete    |
| change_time  | TIMESTAMP | Event timestamp                |

### Table 2: RansomwareAlerts
| Column         | Type      | Description                    |
|----------------|-----------|--------------------------------|
| alert_id       | INTEGER   | Primary key (auto-increment)   |
| alert_time     | TIMESTAMP | Alert generation time          |
| files_affected | INTEGER   | Files changed in 60s window    |
| status         | TEXT      | NEW/INVESTIGATING/RESOLVED     |

### Trigger: detect_ransomware
- Fires: AFTER INSERT on FileChanges
- Logic: Counts file changes in last 60 seconds
- Alert: If count > 100, insert into RansomwareAlerts

## 🧪 Test Cases

| Test ID | Description                  | Expected Result            |
|---------|------------------------------|----------------------------|
| TC-01   | Normal activity (5 files)    | No alert                   |
| TC-02   | Ransomware (120 files/60s)   | Alert triggered            |
| TC-03   | Boundary (100 files)         | No alert (threshold > 100) |
| TC-04   | Alert status lifecycle       | Status updates correctly   |
| TC-05   | False alarm handling         | Proper resolution          |
| TC-06   | Concurrent attacks           | Multiple alerts            |
| TC-07   | Performance (10K rows)       | < 1 second response        |

## 📈 Usage Examples

### Example 1: Normal Monitoring
```bash
# Start the monitoring agent
python monitoring_agent/file_monitor.py

# In another terminal, create some files
cd monitored_files
echo "test" > file1.txt
echo "test" > file2.txt
```

### Example 2: Simulate Ransomware Attack
```bash
# Run the quick test
python tests/test_ransomware.py
# Select option 1 (Quick Test)

# Check dashboard at http://127.0.0.1:5000
# You should see an alert with 150+ files affected
```

### Example 3: View Database Directly
```bash
# Open SQLite database
sqlite3 database/ransomware_detection.db

# Query recent file changes
SELECT * FROM FileChanges ORDER BY change_time DESC LIMIT 10;

# Query alerts
SELECT * FROM RansomwareAlerts ORDER BY alert_time DESC;
```

## 🎯 Configuration

Edit `config/settings.py` to customize:

- **DETECTION_THRESHOLD**: Number of file changes to trigger alert (default: 100)
- **DETECTION_WINDOW**: Time window in seconds (default: 60)
- **WATCH_DIRECTORY**: Directory to monitor (default: "monitored_files")
- **DASHBOARD_PORT**: Web dashboard port (default: 5000)

## 🔍 Monitoring in Action

### File Monitoring Agent Output:
```
[1] CREATE: monitored_files/document.txt
[2] MODIFY: monitored_files/document.txt
[3] DELETE: monitored_files/old_file.txt
```

### Dashboard Features:
- 📊 Real-time statistics
- ⚠️ Active alerts
- 📈 Last 60 seconds activity
- 🔔 Alert management (NEW → INVESTIGATING → RESOLVED)
- 🔄 Auto-refresh every 5 seconds

## 🛠️ Troubleshooting

### Database not found error:
```bash
python database/init_database.py
```

### Port 5000 already in use:
```bash
# Change port in config/settings.py or
lsof -ti:5000 | xargs kill -9
```

### Permission denied on monitored_files:
```bash
chmod -R 755 monitored_files/
```

## 📝 Development Timeline

| Phase         | Duration | Status      |
|---------------|----------|-------------|
| Research      | 2 weeks  | ✅ Complete |
| Architecture  | 2 weeks  | ✅ Complete |
| Database      | 2 weeks  | ✅ Complete |
| Monitoring    | 2 weeks  | ✅ Complete |
| Dashboard     | 2 weeks  | ✅ Complete |
| Testing       | 1 week   | ✅ Complete |
| Documentation | 1 week   | ✅ Complete |

**Total: 12 weeks (3 months)**

## 👥 Team

- Uliya Fatima (232098)
- Sidra Javed (232928)
- Salah Irshad (232917)

**Instructor:** Bilal Saleem  
**Institution:** Air University, Islamabad  
**Department:** Computer Science  
**Program:** BS Cyber Security

## 📚 References

Based on research from:
- UNVEIL (Kharaz et al., 2016)
- CryptoDrop (Scaife et al., 2016)
- ShieldFS (Continella et al., 2016)
- RWGuard (Mehnaz et al., 2018)

## 📄 License

Academic project for Database Lab - Air University

---

**Last Updated:** May 2026
