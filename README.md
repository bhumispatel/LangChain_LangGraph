# LangGraph — Basic Python project

Minimal Python project skeleton.

Quick start:
- Create and activate a virtual environment
- Install dev requirements:
  - Recommended (works when pip isn't on PATH): python -m pip install -r requirements.txt
  - On Windows with the Python launcher: py -m pip install -r requirements.txt
- Run the CLI: python -m langgraph.main --name Alice
- Run tests: pytest

Troubleshooting — "pip : The term 'pip' is not recognized"
- Verify Python is installed: python --version  (or py --version on Windows)
- Check pip via python: python -m pip --version
- Install/upgrade pip: python -m ensurepip --upgrade || python -m pip install --upgrade pip
- If pip still isn't recognized, either:
  - use the python -m pip or py -m pip forms above, or
  - add your Python installation and its Scripts folder to PATH, or
  - run the pip executable directly from the Scripts folder (e.g., C:\Path\To\Python\Scripts\pip.exe)
- See https://pip.pypa.io/ for full installation instructions.

Troubleshooting — pytest command not working
- Ensure a virtual environment is active (or you're using the intended Python): 
  - Windows (PowerShell): .\.venv\Scripts\Activate.ps1
  - Windows (cmd): .\venv\Scripts\activate.bat
  - macOS/Linux: source .venv/bin/activate
- Verify pytest is installed:
  - python -m pip show pytest
  - or install: python -m pip install -r requirements.txt
  - or install directly: python -m pip install pytest
- If the pytest executable isn't on PATH, run tests with the module form:
  - python -m pytest
  - or on Windows with launcher: py -m pytest, python -m pytest -v -s
- Check pytest version / basic check:
  - python -m pytest --version
- If tests aren't discovered:
  - Ensure test files/dirs follow pytest naming (tests/ directory or files named test_*.py)
  - Run a single test explicitly: python -m pytest tests/test_main.py::test_greet -q
- If activating the venv or pip fails, use the earlier pip troubleshooting steps (python -m pip ... or add Python/Scripts to PATH).
- For more info see: https://docs.pytest.org/

Troubleshooting — "ModuleNotFoundError: No module named 'langgraph'"
- Cause: project uses a "src" layout (package under src/), pytest does not add src/ to sys.path by default.
- Quick fixes:
  - Run pytest with src on PYTHONPATH (recommended, no install required)
    - macOS / Linux:
      - PYTHONPATH=src python -m pytest -q
    - Windows (cmd):
      - set PYTHONPATH=src && python -m pytest -q
    - Windows (PowerShell):
      - $env:PYTHONPATH = "src"; python -m pytest -q
  - Install package in editable mode (adds package to environment)
    - python -m pip install -e .
    - or on Windows with launcher: py -m pip install -e .
  - Run pytest via the module form which uses the current interpreter (still needs PYTHONPATH if src not on sys.path):
    - python -m pytest -q
- Checks:
  - Confirm package exists at src/langgraph and contains __init__.py.
  - Confirm you're using the intended Python interpreter: python --version
  - Verify installation: python -m pip show langgraph
- If you prefer a permanent test-time solution, add a pytest.ini or conftest.py to modify PYTHONPATH (not included here).
- More: https://docs.pytest.org/ and https://packaging.python.org/en/latest/guides/packaging-projects/#src-layout