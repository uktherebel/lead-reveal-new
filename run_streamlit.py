#!/usr/bin/env python3
"""
Simple script to run Streamlit with correct Python path setup
"""
import os
import sys
from pathlib import Path

# Add backend directory to Python path
backend_dir = Path(__file__).parent / "backend"
if backend_dir.exists():
    sys.path.insert(0, str(backend_dir))
    print(f"Added {backend_dir} to Python path")

# Change to frontend directory and run streamlit
frontend_dir = Path(__file__).parent / "frontend"
os.chdir(str(frontend_dir))

# Import and run streamlit
import streamlit.web.cli as stcli
sys.argv = ["streamlit", "run", "streamlit_app.py"]
sys.exit(stcli.main())