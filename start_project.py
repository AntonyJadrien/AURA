#!/usr/bin/env python3
"""
AURA Complete Project Startup Script
Starts both backend and frontend servers automatically.

Usage: python start_project.py
"""

import os
import sys
import subprocess
import threading
import time
import signal
import webbrowser
from pathlib import Path

class ProjectStarter:
    def __init__(self):
        self.backend_process = None
        self.frontend_process = None
        self.project_root = Path(__file__).parent
        
    def print_banner(self):
        """Print startup banner."""
        print("=" * 70)
        print("🌟 AURA Geotechnical Risk Assessment - Complete Project Startup")
        print("=" * 70)
        print("🚀 Starting both Backend and Frontend servers...")
        print("⏱️  This may take a few minutes on first run...")
        print("=" * 70)
    
    def check_directories(self):
        """Check if required directories exist."""
        backend_dir = self.project_root / "backend"
        frontend_dir = self.project_root / "frontend"
        
        if not backend_dir.exists():
            print("❌ Backend directory not found!")
            print(f"Expected: {backend_dir}")
            return False
            
        if not frontend_dir.exists():
            print("❌ Frontend directory not found!")
            print(f"Expected: {frontend_dir}")
            return False
            
        if not (backend_dir / "main.py").exists():
            print("❌ Backend main.py not found!")
            return False
            
        if not (frontend_dir / "package.json").exists():
            print("❌ Frontend package.json not found!")
            return False
            
        print("✓ Project structure verified")
        return True
    
    def start_backend(self):
        """Start the backend server."""
        print("\n🔧 Starting Backend Server...")
        backend_dir = self.project_root / "backend"
        
        try:
            # Change to backend directory and start the server
            self.backend_process = subprocess.Popen(
                [sys.executable, "start_dev.py"],
                cwd=backend_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                bufsize=1
            )
            
            # Monitor backend output in a separate thread
            def monitor_backend():
                for line in iter(self.backend_process.stdout.readline, ''):
                    print(f"[Backend] {line.rstrip()}")
                    
            backend_thread = threading.Thread(target=monitor_backend, daemon=True)
            backend_thread.start()
            
            print("✓ Backend server starting...")
            return True
            
        except Exception as e:
            print(f"❌ Failed to start backend: {e}")
            return False
    
    def start_frontend(self):
        """Start the frontend server."""
        print("\n🎨 Starting Frontend Server...")
        frontend_dir = self.project_root / "frontend"
        
        try:
            # Wait a bit for backend to start
            time.sleep(3)
            
            # Change to frontend directory and start the server
            self.frontend_process = subprocess.Popen(
                ["node", "start_dev.js"],
                cwd=frontend_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                bufsize=1
            )
            
            # Monitor frontend output in a separate thread
            def monitor_frontend():
                for line in iter(self.frontend_process.stdout.readline, ''):
                    print(f"[Frontend] {line.rstrip()}")
                    
            frontend_thread = threading.Thread(target=monitor_frontend, daemon=True)
            frontend_thread.start()
            
            print("✓ Frontend server starting...")
            return True
            
        except Exception as e:
            print(f"❌ Failed to start frontend: {e}")
            return False
    
    def wait_for_servers(self):
        """Wait for servers to be ready and open browser."""
        print("\n⏳ Waiting for servers to be ready...")
        
        # Wait for servers to start
        time.sleep(10)
        
        print("\n🎉 Servers should be ready!")
        print("📍 Backend API: http://localhost:8000")
        print("📖 API Docs: http://localhost:8000/docs")
        print("🌐 Frontend: http://localhost:3000")
        print("🔬 Geotechnical Analysis: http://localhost:3000/geotechnical-analysis")
        
        # Open browser
        try:
            print("\n🌐 Opening browser...")
            webbrowser.open("http://localhost:3000")
        except Exception as e:
            print(f"⚠️ Could not open browser automatically: {e}")
        
        print("\n🛑 Press Ctrl+C to stop all servers")
    
    def cleanup(self):
        """Clean up processes."""
        print("\n🛑 Stopping servers...")
        
        if self.backend_process:
            try:
                self.backend_process.terminate()
                self.backend_process.wait(timeout=5)
                print("✓ Backend server stopped")
            except subprocess.TimeoutExpired:
                self.backend_process.kill()
                print("⚠️ Backend server force killed")
            except Exception as e:
                print(f"⚠️ Error stopping backend: {e}")
        
        if self.frontend_process:
            try:
                self.frontend_process.terminate()
                self.frontend_process.wait(timeout=5)
                print("✓ Frontend server stopped")
            except subprocess.TimeoutExpired:
                self.frontend_process.kill()
                print("⚠️ Frontend server force killed")
            except Exception as e:
                print(f"⚠️ Error stopping frontend: {e}")
    
    def run(self):
        """Run the complete project."""
        self.print_banner()
        
        # Check project structure
        if not self.check_directories():
            print("\n❌ Project structure check failed!")
            print("📍 Please run this script from the project root directory:")
            print("   cd E:\\sih4")
            print("   python start_project.py")
            return False
        
        try:
            # Start servers
            if not self.start_backend():
                return False
                
            if not self.start_frontend():
                return False
            
            # Wait and open browser
            self.wait_for_servers()
            
            # Keep running until interrupted
            while True:
                time.sleep(1)
                
                # Check if processes are still running
                if self.backend_process and self.backend_process.poll() is not None:
                    print("⚠️ Backend process stopped unexpectedly")
                    break
                    
                if self.frontend_process and self.frontend_process.poll() is not None:
                    print("⚠️ Frontend process stopped unexpectedly")
                    break
        
        except KeyboardInterrupt:
            print("\n🛑 Shutdown requested by user")
        except Exception as e:
            print(f"\n❌ Unexpected error: {e}")
        finally:
            self.cleanup()
        
        print("\n👋 AURA project stopped. Goodbye!")
        return True

def main():
    """Main function."""
    starter = ProjectStarter()
    
    # Handle Ctrl+C gracefully
    def signal_handler(sig, frame):
        print("\n🛑 Interrupt received, shutting down...")
        starter.cleanup()
        sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)
    
    # Run the project
    success = starter.run()
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()