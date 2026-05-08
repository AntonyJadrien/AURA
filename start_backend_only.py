#!/usr/bin/env python3
"""
Quick Backend Startup Script
File: start_backend_only.py

This script starts only the backend server for AURA.
Use this when you already have the frontend running.

Usage: python start_backend_only.py
"""

import os
import sys
import subprocess
from pathlib import Path

def main():
    """Start only the backend server."""
    print("🚀 Starting AURA Backend Server Only")
    print("=" * 50)
    
    # Check if we're in the right directory
    project_root = Path(__file__).parent
    backend_dir = project_root / "backend"
    
    if not backend_dir.exists():
        print("❌ Error: backend directory not found!")
        print(f"Expected: {backend_dir}")
        print("Please run this script from the project root directory.")
        return False
    
    if not (backend_dir / "start_dev.py").exists():
        print("❌ Error: backend/start_dev.py not found!")
        return False
    
    print(f"📂 Backend directory: {backend_dir}")
    print("🔧 Starting backend server...")
    
    try:
        # Change to backend directory and start server
        os.chdir(backend_dir)
        
        # Start the backend server
        result = subprocess.run([sys.executable, "start_dev.py"], check=True)
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to start backend server: {e}")
        return False
    except KeyboardInterrupt:
        print("\n🛑 Backend server stopped by user")
        return True
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)