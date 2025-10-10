import os
import sys

# Ensure the project's src/ directory is on sys.path so pytest can import the package
_root = os.path.dirname(os.path.dirname(__file__))  # project root
_src = os.path.join(_root, "src")
if _src not in sys.path:
    sys.path.insert(0, _src)