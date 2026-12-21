import pytest

from tinycalc import __version__
from tinycalc.cli import main


def test_cli_add(capsys):
    assert main(["add", "2", "3"]) == 0
    assert capsys.readouterr().out.strip() == "5.0"


def test_cli_div_by_zero(capsys):
    assert main(["div", "1", "0"]) == 1
    assert "Cannot divide by zero" in capsys.readouterr().err


def test_cli_version(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert __version__ in capsys.readouterr().out
