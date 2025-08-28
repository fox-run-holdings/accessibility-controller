#!/usr/bin/env python3
"""
Build Script for Accessibility Assistant Executable
Automates the process of creating a standalone executable.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def build_executable():
    """Build the accessibility assistant executable"""
    print("Building Accessibility Assistant Executable...")
    print("=" * 50)
    
    # Check if PyInstaller is available
    try:
        import PyInstaller
        print(f"✓ PyInstaller version: {PyInstaller.__version__}")
    except ImportError:
        print("✗ PyInstaller not found. Installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller"], check=True)
    
    # Clean previous builds
    print("Cleaning previous builds...")
    for folder in ["build", "dist"]:
        if os.path.exists(folder):
            shutil.rmtree(folder)
    
    # Build the executable
    print("Building executable...")
    cmd = [
        "pyinstaller",
        "--onefile",  # Create a single executable file
        "--windowed",  # No console window (GUI app)
        "--name=AccessibilityAssistant",  # Name of the executable
        "--clean",  # Clean cache
        "main.py"
    ]
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("✓ Build completed successfully!")
        
        # Check if executable was created
        exe_path = Path("dist/AccessibilityAssistant.exe")
        if exe_path.exists():
            size_mb = exe_path.stat().st_size / (1024 * 1024)
            print(f"✓ Executable created: {exe_path}")
            print(f"✓ File size: {size_mb:.1f} MB")
            
            # Create a simple launcher script
            create_launcher()
            
            print("\n" + "=" * 50)
            print("BUILD SUCCESSFUL!")
            print(f"Executable location: {exe_path.absolute()}")
            print("You can now run the Accessibility Assistant without Python installed.")
            print("=" * 50)
            
        else:
            print("✗ Executable not found in dist folder")
            
    except subprocess.CalledProcessError as e:
        print(f"✗ Build failed: {e}")
        print(f"Error output: {e.stderr}")
        return False
    
    return True

def create_launcher():
    """Create a simple launcher script"""
    launcher_content = '''@echo off
echo Starting Accessibility Assistant...
echo.
start "" "dist\\AccessibilityAssistant.exe"
'''
    
    with open("run_accessibility_assistant.bat", "w") as f:
        f.write(launcher_content)
    
    print("✓ Created launcher script: run_accessibility_assistant.bat")

def main():
    """Main build function"""
    print("Accessibility Assistant - Executable Builder")
    print("This will create a standalone executable that doesn't require Python.")
    print()
    
    response = input("Continue with build? (y/n): ").lower().strip()
    if response != 'y':
        print("Build cancelled.")
        return
    
    if build_executable():
        print("\nBuild completed successfully!")
    else:
        print("\nBuild failed. Check the error messages above.")

if __name__ == "__main__":
    main()
