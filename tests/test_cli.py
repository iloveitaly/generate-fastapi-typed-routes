import os
import shutil
import subprocess
import sys
from pathlib import Path

from click.testing import CliRunner

from generate_fastapi_typed_routes import main

# Ensure tests directory is in path so we can import sample_app
sys.path.append(os.path.dirname(__file__))


def test_generate_routes(tmp_path):
    runner = CliRunner()
    output_file = tmp_path / "routes.py"
    tests_dir = os.path.dirname(__file__)

    # We use sample_app from the same directory
    # We must pass the directory so the subprocess can find it via PYTHONPATH
    result = runner.invoke(
        main,
        [
            "--app-module",
            "sample_app:app",
            "--output",
            str(output_file),
            "--directory",
            tests_dir,
        ],
    )

    if result.exit_code != 0:
        print(result.output)

    assert result.exit_code == 0
    assert output_file.exists()

    content = output_file.read_text()
    assert content.startswith(
        '"""\nAuto-generated typed url_path_for functions for FastAPI apps.\n"""'
    )
    assert "from sample_app import app" in content
    assert (
        'def app_url_path_for(name: Literal["create_user"], **path_params: object) -> str: ...'
        in content
    )
    assert (
        'def app_url_path_for(name: Literal["get_item"], **path_params: object) -> str: ...'
        in content
    )
    assert "def app_url_path_for(name: str, **path_params: object) -> str:" in content
    assert (
        "return str(route_context.url_path_for(route.name, **path_params))" in content
    )


def test_generate_routes_with_prefix(tmp_path):
    runner = CliRunner()
    output_file = tmp_path / "routes_custom.py"
    tests_dir = os.path.dirname(__file__)

    result = runner.invoke(
        main,
        [
            "--app-module",
            "sample_app:app",
            "--output",
            str(output_file),
            "--prefix",
            "my_api",
            "--directory",
            tests_dir,
        ],
    )

    if result.exit_code != 0:
        print(result.output)

    assert result.exit_code == 0
    content = output_file.read_text()
    assert (
        'def my_api_url_path_for(\n    name: Literal["create_user"], **path_params: object\n) -> str: ...'
        in content
        or 'def my_api_url_path_for(name: Literal["create_user"], **path_params: object) -> str: ...'
        in content
    )


def test_generate_routes_custom_directory(tmp_path):
    runner = CliRunner()
    app_dir = tmp_path / "subdir"
    app_dir.mkdir()
    (app_dir / "__init__.py").touch()
    (app_dir / "my_app.py").write_text(
        "from fastapi import FastAPI\napp = FastAPI()\n@app.get('/test', name='test_route')\ndef test(): pass"
    )

    # Output path relative to app_dir
    output_filename = "routes_subdir.py"

    result = runner.invoke(
        main,
        [
            "--app-module",
            "my_app:app",
            "--output",
            output_filename,
            "--directory",
            str(app_dir),
        ],
    )

    if result.exit_code != 0:
        print(result.output)

    assert result.exit_code == 0

    # Check that file was created INSIDE app_dir
    expected_output = app_dir / output_filename
    assert expected_output.exists()

    content = expected_output.read_text()
    assert "@overload" not in content
    assert (
        'def app_url_path_for(name: Literal["test_route"], **path_params: object) -> str:'
        in content
    )


def _assert_passes_strict_ty(generated_file: Path, extra_search_path: Path) -> None:
    ty_path = shutil.which("ty")
    assert ty_path is not None
    result = subprocess.run(
        [
            ty_path,
            "check",
            "--error",
            "all",
            "--extra-search-path",
            str(extra_search_path),
            str(generated_file),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_generated_routes_pass_strict_ty(tmp_path: Path) -> None:
    runner = CliRunner()
    tests_dir = Path(__file__).parent

    # Multi-route app with overloads
    multi_output = tmp_path / "routes_multi.py"
    result = runner.invoke(
        main,
        [
            "--app-module",
            "sample_app:app",
            "--output",
            str(multi_output),
            "--directory",
            str(tests_dir),
        ],
    )
    assert result.exit_code == 0, result.output
    _assert_passes_strict_ty(multi_output, tests_dir)

    # Single-route app (no single-overload diagnostic)
    single_dir = tmp_path / "single"
    single_dir.mkdir()
    (single_dir / "single_app.py").write_text(
        "from fastapi import FastAPI\napp = FastAPI()\n@app.get('/ping', name='ping')\ndef ping() -> dict[str, bool]:\n    return {'ok': True}\n"
    )
    single_output = single_dir / "routes_single.py"
    result = runner.invoke(
        main,
        [
            "--app-module",
            "single_app:app",
            "--output",
            single_output.name,
            "--directory",
            str(single_dir),
        ],
    )
    assert result.exit_code == 0, result.output
    _assert_passes_strict_ty(single_output, single_dir)
