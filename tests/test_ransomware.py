"""
Ransomware Detection System - Test Script
Simulates ransomware behavior for testing detection
"""

import os
import time
from datetime import datetime

class RansomwareSimulator:
    def __init__(self, test_directory="monitored_files/test_area"):
        self.test_directory = test_directory
        
    def setup_test_environment(self):
        """Create test directory"""
        if not os.path.exists(self.test_directory):
            os.makedirs(self.test_directory)
        print(f"✓ Test directory created: {self.test_directory}")
    
    def test_normal_activity(self):
        """Test Case TC-01: Normal activity - no alert expected"""
        print("\n" + "="*60)
        print("TEST CASE TC-01: Normal File Activity")
        print("="*60)
        print("Creating 5 files over 5 minutes...")
        
        for i in range(5):
            filepath = os.path.join(self.test_directory, f"normal_file_{i}.txt")
            with open(filepath, 'w') as f:
                f.write(f"Normal file content {i} - {datetime.now()}")
            print(f"  ✓ Created: normal_file_{i}.txt")
            time.sleep(60)  # Wait 1 minute between files
        
        print("\n✓ Test TC-01 Complete: 5 files created over 5 minutes")
        print("Expected: NO ALERT (normal activity)")
    
    def test_ransomware_attack(self):
        """Test Case TC-02: Ransomware simulation - alert expected"""
        print("\n" + "="*60)
        print("TEST CASE TC-02: Ransomware Attack Simulation")
        print("="*60)
        print("Creating 120 files in 60 seconds (simulating mass encryption)...")
        
        start_time = time.time()
        
        for i in range(120):
            filepath = os.path.join(self.test_directory, f"encrypted_file_{i}.locked")
            with open(filepath, 'w') as f:
                f.write(f"ENCRYPTED DATA {i} - {datetime.now()}")
            
            if (i + 1) % 20 == 0:
                print(f"  ✓ Progress: {i + 1}/120 files created")
        
        elapsed = time.time() - start_time
        print(f"\n✓ Test TC-02 Complete: 120 files created in {elapsed:.2f} seconds")
        print("Expected: ALERT TRIGGERED (files_affected=120)")
    
    def test_boundary_condition(self):
        """Test Case TC-03: Exactly 100 files - no alert expected"""
        print("\n" + "="*60)
        print("TEST CASE TC-03: Boundary Condition (Exactly 100 Files)")
        print("="*60)
        print("Creating exactly 100 files in 60 seconds...")
        
        for i in range(100):
            filepath = os.path.join(self.test_directory, f"boundary_file_{i}.txt")
            with open(filepath, 'w') as f:
                f.write(f"Boundary test {i}")
            
            if (i + 1) % 25 == 0:
                print(f"  ✓ Progress: {i + 1}/100 files created")
        
        print("\n✓ Test TC-03 Complete: Exactly 100 files created")
        print("Expected: NO ALERT (threshold is strictly > 100)")
    
    def cleanup_test_files(self):
        """Clean up test files"""
        print("\n" + "="*60)
        print("Cleaning up test files...")
        print("="*60)
        
        count = 0
        for filename in os.listdir(self.test_directory):
            filepath = os.path.join(self.test_directory, filename)
            if os.path.isfile(filepath):
                os.remove(filepath)
                count += 1
        
        print(f"✓ Removed {count} test files")
    
    def run_quick_test(self):
        """Run a quick ransomware simulation test"""
        print("\n" + "="*60)
        print("QUICK RANSOMWARE DETECTION TEST")
        print("="*60)
        
        self.setup_test_environment()
        
        print("\nCreating 150 files rapidly to trigger alert...")
        print("(This should trigger the ransomware detection trigger)")
        
        start_time = time.time()
        
        for i in range(150):
            filepath = os.path.join(self.test_directory, f"test_file_{i}.txt")
            with open(filepath, 'w') as f:
                f.write(f"Test file {i} - {datetime.now()}")
            
            if (i + 1) % 30 == 0:
                print(f"  Progress: {i + 1}/150 files created")
        
        elapsed = time.time() - start_time
        
        print(f"\n✓ Created 150 files in {elapsed:.2f} seconds")
        print("\n⚠️  CHECK THE DASHBOARD FOR ALERT!")
        print("Expected: Alert with files_affected ≥ 150")
        
        print("\nWaiting 10 seconds before cleanup...")
        time.sleep(10)
        
        self.cleanup_test_files()

if __name__ == "__main__":
    simulator = RansomwareSimulator()
    
    print("\n" + "="*60)
    print("RANSOMWARE DETECTION SYSTEM - Test Suite")
    print("="*60)
    print("\nAvailable Tests:")
    print("1. Quick Test (150 files - should trigger alert)")
    print("2. TC-01: Normal Activity Test (5 files over 5 min)")
    print("3. TC-02: Ransomware Simulation (120 files)")
    print("4. TC-03: Boundary Test (100 files)")
    print("5. Cleanup test files")
    
    choice = input("\nSelect test (1-5): ").strip()
    
    if choice == "1":
        simulator.run_quick_test()
    elif choice == "2":
        simulator.setup_test_environment()
        simulator.test_normal_activity()
    elif choice == "3":
        simulator.setup_test_environment()
        simulator.test_ransomware_attack()
    elif choice == "4":
        simulator.setup_test_environment()
        simulator.test_boundary_condition()
    elif choice == "5":
        simulator.setup_test_environment()
        simulator.cleanup_test_files()
    else:
        print("Invalid choice!")
