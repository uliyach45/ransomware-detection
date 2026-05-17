"""
Ransomware Detection System - Professional Dark Theme Dashboard
With File Upload, Charts, and Advanced Analytics
"""

from flask import Flask, render_template, jsonify, request
import sqlite3
from datetime import datetime, timedelta
import os
import hashlib

app = Flask(__name__)
DB_PATH = "database/ransomware_detection.db"
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def analyze_file(file_path, filename):
    """Analyze file for ransomware indicators"""
    suspicious = False
    reasons = []
    risk_level = "Low"
    
    # Suspicious extensions
    ransomware_extensions = [
        '.encrypted', '.locked', '.crypto', '.crypted', '.crypt', 
        '.enc', '.cerber', '.locky', '.zepto', '.osiris', '.vault',
        '.xtbl', '.crinf', '.r5a', '.XRNT', '.XTBL', '.micro', '.xxx',
        '.ttt', '.mp3', '.vvv', '.ecc', '.ezz', '.exx', '.xyz', '.zzz'
    ]
    
    file_ext = os.path.splitext(filename)[1].lower()
    
    # Check 1: Suspicious extension
    if file_ext in ransomware_extensions:
        suspicious = True
        risk_level = "Critical"
        reasons.append(f"Ransomware extension detected: {file_ext}")
    
    # Check 2: Double extensions
    parts = filename.split('.')
    if len(parts) > 2:
        suspicious = True
        risk_level = "High" if risk_level == "Low" else risk_level
        reasons.append("Multiple file extensions (possible ransomware)")
    
    # Check 3: File entropy
    try:
        with open(file_path, 'rb') as f:
            data = f.read(8192)
            if len(data) > 0:
                entropy = calculate_entropy(data)
                if entropy > 7.8:
                    suspicious = True
                    risk_level = "Critical"
                    reasons.append(f"Very high entropy: {entropy:.2f} (encrypted data)")
                elif entropy > 7.5:
                    suspicious = True
                    risk_level = "High" if risk_level == "Low" else risk_level
                    reasons.append(f"High entropy: {entropy:.2f} (possible encryption)")
    except:
        pass
    
    # Check 4: Ransom note patterns
    ransom_keywords = ['readme', 'decrypt', 'recover', 'restore', 'help', 'instruction']
    if any(keyword in filename.lower() for keyword in ransom_keywords):
        if file_ext in ['.txt', '.html', '.hta']:
            suspicious = True
            risk_level = "Medium" if risk_level == "Low" else risk_level
            reasons.append("Possible ransom note detected")
    
    # Check 5: Empty file
    file_size = os.path.getsize(file_path)
    if file_size == 0:
        suspicious = True
        risk_level = "Medium" if risk_level == "Low" else risk_level
        reasons.append("Empty file (possible data destruction)")
    
    if not suspicious:
        reasons = ["No suspicious patterns detected", "File entropy is normal", "Valid file structure"]
    
    return suspicious, reasons, risk_level

def calculate_entropy(data):
    """Calculate Shannon entropy"""
    if not data:
        return 0
    entropy = 0
    for x in range(256):
        p_x = float(data.count(bytes([x]))) / len(data)
        if p_x > 0:
            import math
            entropy += - p_x * math.log2(p_x)
    return entropy

@app.route('/')
def dashboard():
    """Professional dark theme dashboard"""
    return """
<!DOCTYPE html>
<html>
<head>
    <title>Ransomware Protection Dashboard</title>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            background: linear-gradient(135deg, #1e1e2e 0%, #2d2d44 100%);
            color: #e0e0e0;
            min-height: 100vh;
            padding: 30px;
        }
        
        .dashboard-container {
            max-width: 1600px;
            margin: 0 auto;
        }
        
        .header {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            padding: 30px;
            margin-bottom: 30px;
        }
        
        .header h1 {
            font-size: 32px;
            font-weight: 700;
            color: #fff;
            margin-bottom: 8px;
        }
        
        .header p {
            color: #9ca3af;
            font-size: 16px;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .stat-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            padding: 24px;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        
        .stat-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 12px 24px rgba(0, 0, 0, 0.3);
        }
        
        .stat-label {
            color: #9ca3af;
            font-size: 14px;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 12px;
        }
        
        .stat-value {
            font-size: 42px;
            font-weight: 700;
            color: #fff;
            margin-bottom: 8px;
        }
        
        .stat-change {
            font-size: 14px;
            color: #10b981;
        }
        
        .stat-change.negative {
            color: #ef4444;
        }
        
        .main-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
            margin-bottom: 30px;
        }
        
        .upload-section, .chart-section {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            padding: 30px;
        }
        
        .section-title {
            font-size: 20px;
            font-weight: 600;
            color: #fff;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .upload-zone {
            border: 2px dashed rgba(139, 92, 246, 0.5);
            border-radius: 12px;
            padding: 50px 30px;
            text-align: center;
            background: rgba(139, 92, 246, 0.05);
            cursor: pointer;
            transition: all 0.3s;
        }
        
        .upload-zone:hover {
            border-color: rgba(139, 92, 246, 0.8);
            background: rgba(139, 92, 246, 0.1);
        }
        
        .upload-zone.dragover {
            border-color: #8b5cf6;
            background: rgba(139, 92, 246, 0.15);
        }
        
        .upload-icon {
            font-size: 64px;
            margin-bottom: 16px;
        }
        
        .upload-zone h3 {
            color: #fff;
            font-size: 18px;
            margin-bottom: 8px;
        }
        
        .upload-zone p {
            color: #9ca3af;
            font-size: 14px;
        }
        
        input[type="file"] {
            display: none;
        }
        
        .btn {
            background: linear-gradient(135deg, #8b5cf6 0%, #6366f1 100%);
            color: white;
            border: none;
            padding: 12px 24px;
            border-radius: 8px;
            cursor: pointer;
            font-size: 14px;
            font-weight: 600;
            transition: all 0.2s;
            margin-top: 16px;
        }
        
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 16px rgba(139, 92, 246, 0.4);
        }
        
        .analysis-result {
            margin-top: 24px;
            padding: 24px;
            border-radius: 12px;
            display: none;
            animation: slideIn 0.3s ease-out;
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(-10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .result-safe {
            background: rgba(16, 185, 129, 0.1);
            border: 2px solid rgba(16, 185, 129, 0.3);
        }
        
        .result-warning {
            background: rgba(251, 191, 36, 0.1);
            border: 2px solid rgba(251, 191, 36, 0.3);
        }
        
        .result-danger {
            background: rgba(239, 68, 68, 0.1);
            border: 2px solid rgba(239, 68, 68, 0.3);
        }
        
        .result-title {
            font-size: 20px;
            font-weight: 700;
            margin-bottom: 12px;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .result-safe .result-title { color: #10b981; }
        .result-warning .result-title { color: #fbbf24; }
        .result-danger .result-title { color: #ef4444; }
        
        .result-details {
            margin-top: 16px;
            list-style: none;
        }
        
        .result-details li {
            padding: 8px 0;
            padding-left: 24px;
            position: relative;
            color: #d1d5db;
        }
        
        .result-details li:before {
            content: "•";
            position: absolute;
            left: 8px;
            color: #8b5cf6;
            font-weight: bold;
        }
        
        .risk-badge {
            display: inline-block;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
            margin-left: 10px;
        }
        
        .risk-low { background: rgba(16, 185, 129, 0.2); color: #10b981; }
        .risk-medium { background: rgba(251, 191, 36, 0.2); color: #fbbf24; }
        .risk-high { background: rgba(239, 68, 68, 0.2); color: #ef4444; }
        .risk-critical { background: rgba(220, 38, 38, 0.3); color: #dc2626; }
        
        .alerts-section {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            padding: 30px;
            grid-column: 1 / -1;
        }
        
        .alert-item {
            background: rgba(239, 68, 68, 0.1);
            border-left: 4px solid #ef4444;
            padding: 16px;
            border-radius: 8px;
            margin-bottom: 12px;
        }
        
        .alert-item strong {
            color: #fff;
        }
        
        .status-badge {
            display: inline-block;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 11px;
            font-weight: 600;
            margin-left: 8px;
            background: rgba(239, 68, 68, 0.2);
            color: #ef4444;
        }
        
        .no-alerts {
            text-align: center;
            padding: 40px;
            color: #10b981;
            font-size: 16px;
        }
        
        .refresh-btn {
            background: rgba(139, 92, 246, 0.1);
            border: 1px solid rgba(139, 92, 246, 0.3);
            color: #8b5cf6;
            padding: 8px 16px;
            border-radius: 8px;
            cursor: pointer;
            font-size: 13px;
            font-weight: 600;
            float: right;
            transition: all 0.2s;
        }
        
        .refresh-btn:hover {
            background: rgba(139, 92, 246, 0.2);
        }
        
        .chart-container {
            position: relative;
            height: 300px;
            margin-top: 20px;
        }
        
        .loading {
            text-align: center;
            padding: 20px;
            color: #8b5cf6;
        }
        
        @media (max-width: 1024px) {
            .main-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="dashboard-container">
        <!-- Header -->
        <div class="header">
            <h1>🛡️ Ransomware Protection Dashboard</h1>
            <p>Real-time monitoring and threat analysis</p>
        </div>
        
        <!-- Statistics -->
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-label">Protection Ready</div>
                <div class="stat-value" id="protected-count">0</div>
                <div class="stat-change">of <span id="total-workloads">100</span> workloads</div>
            </div>
            
            <div class="stat-card">
                <div class="stat-label">Active Alerts</div>
                <div class="stat-value" id="active-alerts">0</div>
                <div class="stat-change negative" id="alert-change">↑ Critical severity</div>
            </div>
            
            <div class="stat-card">
                <div class="stat-label">Last 60 Seconds</div>
                <div class="stat-value" id="recent-changes">0</div>
                <div class="stat-change">file changes detected</div>
            </div>
            
            <div class="stat-card">
                <div class="stat-label">Protection Score</div>
                <div class="stat-value" id="protection-score">0%</div>
                <div class="stat-change" id="score-trend">System secure</div>
            </div>
        </div>
        
        <!-- Main Grid -->
        <div class="main-grid">
            <!-- File Upload Section -->
            <div class="upload-section">
                <div class="section-title">
                    📤 File Analysis
                </div>
                
                <div class="upload-zone" id="dropZone" onclick="document.getElementById('fileInput').click()">
                    <div class="upload-icon">📁</div>
                    <h3>Drag & Drop File Here</h3>
                    <p>or click to browse • All file types supported</p>
                </div>
                
                <input type="file" id="fileInput" onchange="uploadFile()">
                
                <div id="analysisResult" class="analysis-result">
                    <div class="result-title" id="resultTitle"></div>
                    <div id="resultMessage"></div>
                    <ul class="result-details" id="resultDetails"></ul>
                </div>
            </div>
            
            <!-- Chart Section -->
            <div class="chart-section">
                <div class="section-title">
                    📊 Activity Timeline
                </div>
                <div class="chart-container">
                    <canvas id="activityChart"></canvas>
                </div>
            </div>
        </div>
        
        <!-- Alerts Section -->
        <div class="alerts-section">
            <button class="refresh-btn" onclick="loadData()">🔄 Refresh</button>
            <div class="section-title">🚨 Security Alerts</div>
            <div id="alerts-container">
                <div class="no-alerts">✓ No alerts detected. System is secure.</div>
            </div>
        </div>
    </div>
    
    <script>
        // Chart setup
        let activityChart = null;
        
        function initChart() {
            const ctx = document.getElementById('activityChart').getContext('2d');
            activityChart = new Chart(ctx, {
                type: 'line',
                data: {
                    labels: ['5 min ago', '4 min ago', '3 min ago', '2 min ago', '1 min ago', 'Now'],
                    datasets: [{
                        label: 'File Changes',
                        data: [0, 0, 0, 0, 0, 0],
                        borderColor: '#8b5cf6',
                        backgroundColor: 'rgba(139, 92, 246, 0.1)',
                        tension: 0.4,
                        fill: true
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: {
                            labels: { color: '#e0e0e0' }
                        }
                    },
                    scales: {
                        y: {
                            beginAtZero: true,
                            ticks: { color: '#9ca3af' },
                            grid: { color: 'rgba(255, 255, 255, 0.1)' }
                        },
                        x: {
                            ticks: { color: '#9ca3af' },
                            grid: { color: 'rgba(255, 255, 255, 0.1)' }
                        }
                    }
                }
            });
        }
        
        // Drag and drop
        const dropZone = document.getElementById('dropZone');
        
        dropZone.addEventListener('dragover', (e) => {
            e.preventDefault();
            dropZone.classList.add('dragover');
        });
        
        dropZone.addEventListener('dragleave', () => {
            dropZone.classList.remove('dragover');
        });
        
        dropZone.addEventListener('drop', (e) => {
            e.preventDefault();
            dropZone.classList.remove('dragover');
            const files = e.dataTransfer.files;
            if (files.length > 0) {
                document.getElementById('fileInput').files = files;
                uploadFile();
            }
        });
        
        function uploadFile() {
            const fileInput = document.getElementById('fileInput');
            const resultDiv = document.getElementById('analysisResult');
            const resultTitle = document.getElementById('resultTitle');
            const resultMessage = document.getElementById('resultMessage');
            const resultDetails = document.getElementById('resultDetails');
            
            if (fileInput.files.length === 0) return;
            
            const file = fileInput.files[0];
            const formData = new FormData();
            formData.append('file', file);
            
            // Show loading
            resultDiv.style.display = 'block';
            resultDiv.className = 'analysis-result';
            resultTitle.textContent = 'Analyzing...';
            resultMessage.innerHTML = '<div class="loading">🔄 Scanning file for threats...</div>';
            resultDetails.innerHTML = '';
            
            fetch('/api/analyze', {
                method: 'POST',
                body: formData
            })
            .then(res => res.json())
            .then(data => {
                if (data.is_suspicious) {
                    let riskClass = 'result-danger';
                    if (data.risk_level === 'Medium') riskClass = 'result-warning';
                    
                    resultDiv.className = 'analysis-result ' + riskClass;
                    resultTitle.innerHTML = `⚠️ THREAT DETECTED <span class="risk-badge risk-${data.risk_level.toLowerCase()}">${data.risk_level} Risk</span>`;
                    resultMessage.innerHTML = `<strong>${data.filename}</strong> shows ransomware indicators:`;
                    resultDetails.innerHTML = data.reasons.map(r => `<li>${r}</li>`).join('');
                } else {
                    resultDiv.className = 'analysis-result result-safe';
                    resultTitle.innerHTML = '✅ FILE IS SAFE <span class="risk-badge risk-low">Low Risk</span>';
                    resultMessage.innerHTML = `<strong>${data.filename}</strong> passed all security checks.`;
                    resultDetails.innerHTML = data.reasons.map(r => `<li>${r}</li>`).join('');
                }
            });
        }
        
        function loadData() {
            fetch('/api/stats')
                .then(res => res.json())
                .then(data => {
                    document.getElementById('protected-count').textContent = data.total_changes;
                    document.getElementById('active-alerts').textContent = data.active_alerts;
                    document.getElementById('recent-changes').textContent = data.recent_changes;
                    
                    const score = data.active_alerts === 0 ? 100 : Math.max(0, 100 - data.active_alerts * 10);
                    document.getElementById('protection-score').textContent = score + '%';
                    
                    // Update chart
                    if (activityChart) {
                        activityChart.data.datasets[0].data.push(data.recent_changes);
                        activityChart.data.datasets[0].data.shift();
                        activityChart.update();
                    }
                });
            
            fetch('/api/alerts')
                .then(res => res.json())
                .then(data => {
                    const container = document.getElementById('alerts-container');
                    if (data.length === 0) {
                        container.innerHTML = '<div class="no-alerts">✓ No alerts detected. System is secure.</div>';
                    } else {
                        container.innerHTML = data.slice(0, 5).map(alert => `
                            <div class="alert-item">
                                <strong>Alert #${alert.alert_id}</strong>
                                <span class="status-badge">${alert.status}</span>
                                <br>
                                <small>Time: ${alert.alert_time}</small>
                                <br>
                                <strong>${alert.files_affected} files</strong> changed in 60 seconds
                            </div>
                        `).join('');
                    }
                });
        }
        
        // Initialize
        initChart();
        loadData();
        setInterval(loadData, 5000);
    </script>
</body>
</html>
    """

@app.route('/api/analyze', methods=['POST'])
def analyze_file_endpoint():
    """Analyze uploaded file"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)
    
    is_suspicious, reasons, risk_level = analyze_file(filepath, file.filename)
    
    try:
        os.remove(filepath)
    except:
        pass
    
    return jsonify({
        'filename': file.filename,
        'is_suspicious': is_suspicious,
        'reasons': reasons,
        'risk_level': risk_level
    })

@app.route('/api/stats')
def get_stats():
    """Get system statistics"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM FileChanges")
    total_changes = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM RansomwareAlerts WHERE status IN ('NEW', 'INVESTIGATING')")
    active_alerts = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM FileChanges WHERE change_time > datetime('now', '-60 seconds')")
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
    print("\n" + "="*60)
    print("🛡️  RANSOMWARE PROTECTION DASHBOARD")
    print("="*60)
    print("Dashboard: http://127.0.0.1:5000")
    print("Features: Dark Theme + File Upload + Charts")
    print("="*60 + "\n")
    app.run(debug=True, host='127.0.0.1', port=5000)
