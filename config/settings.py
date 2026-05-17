# Ransomware Detection System Configuration File

# Database Configuration
DATABASE_PATH = "database/ransomware_detection.db"
DATABASE_TYPE = "sqlite"  # sqlite or mysql

# Monitoring Configuration
WATCH_DIRECTORY = "monitored_files"
MONITOR_RECURSIVE = True

# Detection Configuration
DETECTION_THRESHOLD = 100  # Number of file changes
DETECTION_WINDOW = 60      # Time window in seconds

# Alert Configuration
ALERT_EMAIL_ENABLED = False
ALERT_SMS_ENABLED = False
EMAIL_RECIPIENTS = []  # Add email addresses
SMS_RECIPIENTS = []    # Add phone numbers

# Dashboard Configuration
DASHBOARD_HOST = "127.0.0.1"
DASHBOARD_PORT = 5000
DEBUG_MODE = True

# Logging Configuration
LOG_DIRECTORY = "logs"
LOG_LEVEL = "INFO"
