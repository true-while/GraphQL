#!/usr/bin/env python3
"""
Setup script for GitHub GraphQL Demo Application
Run this script to set up the environment and install dependencies
"""

import os
import sys
import subprocess
from pathlib import Path


def main():
    """Main setup function"""
    print("\n" + "=" * 60)
    print("GitHub GraphQL Demo - Setup Script")
    print("=" * 60 + "\n")
    
    # Check Python version
    if sys.version_info < (3, 7):
        print("Error: Python 3.7 or higher is required")
        sys.exit(1)
    
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected\n")
    
    # Create .env from .env.example if it doesn't exist
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if not env_file.exists() and env_example.exists():
        print("Creating .env file from .env.example...")
        with open(env_example, "r") as f:
            example_content = f.read()
        with open(env_file, "w") as f:
            f.write(example_content)
        print("✓ .env file created\n")
    
    # Install dependencies
    print("Installing Python dependencies...")
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"]
        )
        print("✓ Dependencies installed\n")
    except subprocess.CalledProcessError:
        print("✗ Failed to install dependencies")
        sys.exit(1)
    
    # Print next steps
    print("=" * 60)
    print("Setup Complete!")
    print("=" * 60 + "\n")
    print("Next steps:")
    print("1. Edit .env file and add your GitHub Personal Access Token")
    print("   Get one at: https://github.com/settings/tokens")
    print("\n2. Run the demo:")
    print("   python main.py --demo")
    print("\n3. Or use interactive mode:")
    print("   python main.py")
    print("\n" + "=" * 60 + "\n")


if __name__ == "__main__":
    main()
