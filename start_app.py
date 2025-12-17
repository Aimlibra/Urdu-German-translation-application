#!/usr/bin/env python3
"""
Start the Urdu-German Translation Application
"""
import sys
import os

# Add the project directory to the path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main import main

if __name__ == "__main__":
    main()