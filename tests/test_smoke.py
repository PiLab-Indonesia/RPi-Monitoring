import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_python_files_parse():
    py_files = [
        p for p in ROOT.rglob("*.py")
        if ".git" not in p.parts
    ]
    assert py_files, "Expected at least one Python file in repository"
    for path in py_files:
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
