from io import StringIO
from pathlib import Path

from xdis.version_info import PythonImplementation

from decompyle3.main import decompile_file
from decompyle3.parsers.main import get_python_parser
from decompyle3.scanner import get_scanner


def test_get_scanner():
    # See that we can retrieve a scanner using a full version number
    assert get_scanner((3, 7, 3), PythonImplementation.CPython)
    assert get_scanner((3, 7, 3), PythonImplementation.PyPy)


def test_get_parser():
    # See that we can retrieve a sparser using a full version number
    assert get_python_parser((3, 7, 3))


def test_decompile_python38_file():
    fixture = (
        Path(__file__).resolve().parents[1]
        / "test"
        / "bytecode_3.8"
        / "run"
        / "02_named_expr.pyc"
    )
    out = StringIO()
    decompile_file(str(fixture), outstream=out)
    assert "(a := 10)" in out.getvalue()
