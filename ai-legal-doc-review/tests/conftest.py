"""tests/conftest.py — shared fixtures"""
import pytest
import sys
from pathlib import Path

# Ensure project root in path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
