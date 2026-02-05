import sys
from pathlib import Path

# Add project root to sys.path so tests can import from src/
sys.path.insert(0, str(Path(__file__).parent))
