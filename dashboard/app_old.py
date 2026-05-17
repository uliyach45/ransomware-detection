"""
Ransomware Detection System - Security Dashboard
Web interface for viewing alerts and system status
"""

from flask import Flask, render_template, jsonify, request
import sqlite3
from datetime import datetime, timedelta
import os

app = Flask(__name__)
DB_PATH = "database/ransomware_detection.db"

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def dashboard():
    """Main dashboard page"""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Ransomware Detection System - Dashboard</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }
            .container {
                max-width: 1200px;
                margin: 0 auto;
            }
            .header {
                background: white;
                padding: 20px 30px;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                margin-bottom: 20px;
            }
            h1 { color: #333; font-size: 28px; }
            .subtitle { color: #666; margin-top: 5px; }
            .stats {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 20px;
                margin-bottom: 20px;
            }
            .stat-card {
                background: white;
                padding: 25px;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }
            .stat-label {
                color: #888;
                font-size: 14px;
                text-transform: uppercase;
                letter-spacing: 0.5px;
            }
            .stat-value {
                font-size: 36px;
                font-weight: bold;
                color: #667eea;
                margin-top: 10px;
            }
            .alerts-section {
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }
            .section-title {
                font-size: 20px;
                color: #333;
                margin-bottom: 20px;
                border-bottom: 2px solid #667eea;
                padding-bottom: 10px;
            }
            .alert-item {
                padding: 15px;
                border-left: 4px solid #e74c3c;
                background: #fee;
                margin-bottom: 10px;
                border-radius: 5px;
            }
            .alert-new { border-left-color: #e74c3c; background: #fee; }
            .alert-investigating { border-left-color: #f39c12; background: #fef5e7; }
            .alert-resolved { border-left-color: #27ae60; background: #eafaf1; }
            .status-badge {
                display: inline-block;
                padding: 4px 12px;
                border-radius: 20px;
                font-size: 12px;
                font-weight: bold;
                margin-left: 10px;
            }
            .status-NEW { background: #e74c3c; color: white; }
            .status-INVESTIGATING { background: #f39c12; color: white; }
            .status-RESOLVED { background: #27ae60; color: white; }
            .no-alerts {
                text-align: center;
                color: #27ae60;
                padding: 40px;
                font-size: 18px;
            }
            .refresh-btn {
                background: #667eea;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                cursor: pointer;
                font-size: 14px;
                margin-bottom: 20px;
            }
            .refresh-btn:hover { background: #5568d3; }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🛡️ Ransomware Detection System</h1>
                <div class="subtitle">Real-Time Security Monitoring Dashboard</div>
            </div>
            
            <div class="stats">
                <div class="stat-card">
                    <div class="stat-label">Total File Changes</div>
                    <div class="stat-value" id="total-changes">0</div>
                </div>
                <div class="stat-card">
                    <div class="stat-label">Active Alerts</div>
                    <div class="stat-value" id="active-alerts">0</div>
                </div>
                <div class="stat-card">
                    <div class="stat-label">Last 60 Seconds</div>
                    <div class="stat-value" id="recent-changes">0</div>
                </div>
                <div class="stat-card">
                    <div class="stat-label">System Status</div>
                    <div class="stat-value" style="font-size: 24px; color: #27ae60;" id="system-status">
                        ✓ PROTECTED
                    </div>
                </div>
            </div>
            
            <div class="alerts-section">
                <button class="refresh-btn" onclick="loadData()">🔄 Refresh</button>
                <div class="section-title">Security Alerts</div>
                <div id="alerts-container">
                    <div class="no-alerts">No alerts detected. System is secure.</div>
                </div>
            </div>
        </div>
        
        <script>
            function loadData() {
                // Load statistics
                fetch('/api/stats')
                    .then(res => res.json())
                    .then(data => {
                        document.getElementById('total-changes').textContent = data.total_changes;
                        document.getElementById('active-alerts').textContent = data.active_alerts;
                        document.getElementById('recent-changes').textContent = data.recent_changes;
                        
                        if (data.active_alerts > 0) {
                            document.getElementById('system-status').innerHTML = '⚠️ ALERT';
                            document.getElementById('system-status').style.color = '#e74c3c';
                        } else {
                            document.getElementById('system-status').innerHTML = '✓ PROTECTED';
                            document.getElementById('system-status').style.color = '#27ae60';
                        }
                    });
                
                // Load alerts
                fetch('/api/alerts')
                    .then(res => res.json())
                    .then(data => {
                        const container = document.getElementById('alerts-container');
                        if (data.length === 0) {
                            container.innerHTML = '<div class="no-alerts">No alerts detected. System is secure.</div>';
                        } else {
                            container.innerHTML = data.map(alert => `
                                <div class="alert-item alert-${alert.status.toLowerCase()}">
                                    <strong>Alert #${alert.alert_id}</strong>
                                    <span class="status-badge status-${alert.status}">${alert.status}</span>
                                    <br>
                                    <small>Time: ${alert.alert_time}</small>
                                    <br>
                                    <strong>${alert.files_affected} files</strong> changed in 60 seconds
                                </div>
                            `).join('');
                        }
                    });
            }
            
            // Auto-refresh every 5 seconds
            loadData();
            setInterval(loadData, 5000);
        </script>
    </body>
    </html>
    """

@app.route('/api/stats')
def get_stats():
    """Get system statistics"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Total file changes
    cursor.execute("SELECT COUNT(*) FROM FileChanges")
    total_changes = cursor.fetchone()[0]
    
    # Active alerts (NEW or INVESTIGATING)
    cursor.execute("""
        SELECT COUNT(*) FROM RansomwareAlerts 
        WHERE status IN ('NEW', 'INVESTIGATING')
    """)
    active_alerts = cursor.fetchone()[0]
    
    # Recent changes (last 60 seconds)
    cursor.execute("""
        SELECT COUNT(*) FROM FileChanges 
        WHERE change_time > datetime('now', '-60 seconds')
    """)
    recent_changes = cursor.fetchone()[0]
    
    conn.close()
    
    return jsonify({
        'total_changes': total_changes,
        'active_alerts': active_alerts,
        'recent_changes': recent_changes
    })

@app.route('/api/alerts')
def get_alerts():
    """Get all alerts"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT alert_id, alert_time, files_affected, status 
        FROM RansomwareAlerts 
        ORDER BY alert_time DESC 
        LIMIT 20
    """)
    
    alerts = []
    for row in cursor.fetchall():
        alerts.append({
            'alert_id': row[0],
            'alert_time': row[1],
            'files_affected': row[2],
            'status': row[3]
        })
    
    conn.close()
    return jsonify(alerts)

if __name__ == '__main__':
    if not os.path.exists(DB_PATH):
        print("ERROR: Database not found!")
        print("Please run: python database/init_database.py")
    else:
        print("\n" + "="*60)
        print("RANSOMWARE DETECTION SYSTEM - Security Dashboard")
        print("="*60)
        print("Dashboard URL: http://127.0.0.1:5000")
        print("="*60 + "\n")
        app.run(debug=True, host='127.0.0.1', port=5000)
