"""
Ransomware Detection System - Database Initialization Script
Creates tables, indexes, and triggers for ransomware detection
"""

import sqlite3
import os
from datetime import datetime

class DatabaseSetup:
    def __init__(self, db_path="ransomware_detection.db"):
        self.db_path = db_path
        self.conn = None
        
    def connect(self):
        """Establish database connection"""
        self.conn = sqlite3.connect(self.db_path)
        print(f"✓ Connected to database: {self.db_path}")
        return self.conn
    
    def create_tables(self):
        """Create FileChanges and RansomwareAlerts tables"""
        cursor = self.conn.cursor()
        
        # Table 1: FileChanges
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS FileChanges (
                change_id INTEGER PRIMARY KEY AUTOINCREMENT,
                file_path TEXT NOT NULL,
                operation TEXT NOT NULL,
                change_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        print("✓ Table 'FileChanges' created")
        
        # Table 2: RansomwareAlerts
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS RansomwareAlerts (
                alert_id INTEGER PRIMARY KEY AUTOINCREMENT,
                alert_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                files_affected INTEGER,
                status TEXT DEFAULT 'NEW'
            )
        """)
        print("✓ Table 'RansomwareAlerts' created")
        
        self.conn.commit()
    
    def create_indexes(self):
        """Create indexes for performance optimization"""
        cursor = self.conn.cursor()
        
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_time 
            ON FileChanges(change_time)
        """)
        print("✓ Index 'idx_time' created on FileChanges")
        
        self.conn.commit()
    
    def create_trigger(self):
        """Create ransomware detection trigger"""
        cursor = self.conn.cursor()
        
        # Drop trigger if exists (for re-initialization)
        cursor.execute("DROP TRIGGER IF EXISTS detect_ransomware")
        
        # Create the detection trigger
        cursor.execute("""
            CREATE TRIGGER detect_ransomware
            AFTER INSERT ON FileChanges
            BEGIN
                INSERT INTO RansomwareAlerts (files_affected)
                SELECT COUNT(*) FROM FileChanges
                WHERE change_time > datetime('now', '-60 seconds')
                HAVING COUNT(*) > 100;
            END
        """)
        print("✓ Trigger 'detect_ransomware' created (threshold: 100 files/60 seconds)")
        
        self.conn.commit()
    
    def verify_setup(self):
        """Verify database setup"""
        cursor = self.conn.cursor()
        
        # Check tables
        cursor.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='table' AND name IN ('FileChanges', 'RansomwareAlerts')
        """)
        tables = cursor.fetchall()
        print(f"\n✓ Tables found: {[t[0] for t in tables]}")
        
        # Check trigger
        cursor.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='trigger' AND name='detect_ransomware'
        """)
        trigger = cursor.fetchone()
        if trigger:
            print(f"✓ Trigger found: {trigger[0]}")
        
        return True
    
    def initialize(self):
        """Run complete database initialization"""
        print("\n" + "="*60)
        print("RANSOMWARE DETECTION SYSTEM - Database Initialization")
        print("="*60 + "\n")
        
        self.connect()
        self.create_tables()
        self.create_indexes()
        self.create_trigger()
        self.verify_setup()
        
        print("\n" + "="*60)
        print("DATABASE SETUP COMPLETE!")
        print("="*60 + "\n")
        
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
            print("✓ Database connection closed")

if __name__ == "__main__":
    db_setup = DatabaseSetup("database/ransomware_detection.db")
    db_setup.initialize()
    db_setup.close()
