import lr_model


def test_version() -> None:
    assert lr_model.__version__


def test_cli_version() -> None:
    from typer.testing import CliRunner

    from lr_model.cli import app

    result = CliRunner().invoke(app, ["version"])
    assert result.exit_code == 0
    assert lr_model.__version__ in result.output
