"""Test generate-fastapi-typed-routes."""

from pathlib import Path

import generate_fastapi_typed_routes


def test_import() -> None:
    """Test that the package can be imported."""
    assert isinstance(generate_fastapi_typed_routes.__name__, str)


def test_version() -> None:
    """Test that the version is available."""
    assert isinstance(generate_fastapi_typed_routes.__version__, str)


def test_py_typed_marker_exists() -> None:
    """Test that the PEP 561 py.typed marker is present in the package."""
    package_dir = Path(generate_fastapi_typed_routes.__file__).parent
    assert (package_dir / "py.typed").is_file()
