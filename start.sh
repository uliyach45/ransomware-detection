#!/bin/bash

# Ransomware Detection System - Startup Script

echo "============================================================"
echo "RANSOMWARE DETECTION SYSTEM - Startup"
echo "============================================================"
echo ""

# Check if database exists
if [ ! -f "database/ransomware_detection.db" ]; then
    echo "⚠️  Database not found. Initializing..."
    python database/init_database.py
    echo ""
fi

echo "Available Options:"
echo "1. Start File Monitoring Agent"
echo "2. Start Security Dashboard"
echo "3. Run Tests (Ransomware Simulation)"
echo "4. View Database Stats"
echo "5. Start Everything (Monitoring + Dashboard)"
echo ""

read -p "Select option (1-5): " choice

case $choice in
    1)
        echo ""
        echo "Starting File Monitoring Agent..."
        python monitoring_agent/file_monitor.py
        ;;
    2)
        echo ""
        echo "Starting Security Dashboard..."
        echo "Open browser at: http://127.0.0.1:5000"
        python dashboard/app.py
        ;;
    3)
        echo ""
        echo "Starting Test Suite..."
        python tests/test_ransomware.py
        ;;
    4)
        echo ""
        echo "Database Statistics:"
        echo "===================="
        sqlite3 database/ransomware_detection.db "SELECT 'Total File Changes: ' || COUNT(*) FROM FileChanges;"
        sqlite3 database/ransomware_detection.db "SELECT 'Total Alerts: ' || COUNT(*) FROM RansomwareAlerts;"
        sqlite3 database/ransomware_detection.db "SELECT 'Active Alerts: ' || COUNT(*) FROM RansomwareAlerts WHERE status IN ('NEW', 'INVESTIGATING');"
        echo ""
        echo "Recent Alerts:"
        sqlite3 database/ransomware_detection.db "SELECT alert_id, alert_time, files_affected, status FROM RansomwareAlerts ORDER BY alert_time DESC LIMIT 5;" -header -column
        ;;
    5)
        echo ""
        echo "⚠️  Starting both monitoring and dashboard..."
        echo "⚠️  Note: This will open 2 processes. Use Ctrl+C to stop both."
        echo ""
        python monitoring_agent/file_monitor.py &
        MONITOR_PID=$!
        sleep 2
        python dashboard/app.py &
        DASHBOARD_PID=$!
        
        echo ""
        echo "✓ Monitoring Agent PID: $MONITOR_PID"
        echo "✓ Dashboard PID: $DASHBOARD_PID"
        echo "✓ Dashboard URL: http://127.0.0.1:5000"
        echo ""
        echo "Press Ctrl+C to stop all services..."
        
        # Wait for Ctrl+C
        trap "kill $MONITOR_PID $DASHBOARD_PID; exit" INT
        wait
        ;;
    *)
        echo "Invalid option!"
        ;;
esac
