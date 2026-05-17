"""
Ransomware Detection System - File Monitoring Agent
Monitors file system changes and logs to database
"""

import sys
import time
import sqlite3
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import os

class FileMonitoringAgent(FileSystemEventHandler):
    def __init__(self, db_path, watch_directory):
        self.db_path = db_path
        self.watch_directory = watch_directory
        self.event_count = 0
        
    def get_db_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_path)
    
    def log_file_change(self, file_path, operation):
        """Log file change to database"""
        try:
            conn = self.get_db_connection()
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT INTO FileChanges (file_path, operation, change_time)
                VALUES (?, ?, ?)
            """, (file_path, operation, datetime.now()))
            
            conn.commit()
            conn.close()
            
            self.event_count += 1
            print(f"[{self.event_count}] {operation.upper()}: {file_path}")
            
        except Exception as e:
            print(f"Error logging file change: {e}")
    
    def on_created(self, event):
        """Handle file creation events"""
        if not event.is_directory:
            self.log_file_change(event.src_path, 'create')
    
    def on_modified(self, event):
        """Handle file modification events"""
        if not event.is_directory:
            self.log_file_change(event.src_path, 'modify')
    
    def on_deleted(self, event):
        """Handle file deletion events"""
        if not event.is_directory:
            self.log_file_change(event.src_path, 'delete')
    
    def on_moved(self, event):
        """Handle file rename/move events"""
        if not event.is_directory:
            self.log_file_change(event.dest_path, 'rename')

class MonitoringService:
    def __init__(self, db_path, watch_directory):
        self.db_path = db_path
        self.watch_directory = watch_directory
        self.observer = None
        
    def start(self):
        """Start the file monitoring service"""
        print("\n" + "="*60)
        print("RANSOMWARE DETECTION SYSTEM - File Monitoring Agent")
        print("="*60)
        print(f"Database: {self.db_path}")
        print(f"Monitoring: {self.watch_directory}")
        print("="*60 + "\n")
        
        # Ensure directory exists
        if not os.path.exists(self.watch_directory):
            os.makedirs(self.watch_directory)
            print(f"✓ Created monitoring directory: {self.watch_directory}")
        
        # Setup monitoring
        event_handler = FileMonitoringAgent(self.db_path, self.watch_directory)
        self.observer = Observer()
        self.observer.schedule(event_handler, self.watch_directory, recursive=True)
        self.observer.start()
        
        print("✓ File monitoring started")
        print("✓ Watching for file system changes...")
        print("\nPress Ctrl+C to stop monitoring\n")
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop()
    
    def stop(self):
        """Stop the monitoring service"""
        if self.observer:
            self.observer.stop()
            self.observer.join()
        print("\n\n✓ Monitoring stopped")

if __name__ == "__main__":
    # Configuration
    DB_PATH = "database/ransomware_detection.db"
    WATCH_DIRECTORY = "monitored_files"
    
    # Check if database exists
    if not os.path.exists(DB_PATH):
        print("ERROR: Database not found!")
        print("Please run: python3 database/init_database.py")
        sys.exit(1)
    
    # Start monitoring
    service = MonitoringService(DB_PATH, WATCH_DIRECTORY)
    service.start()
