################################################################################
# Copyright © 2025 Analog Devices, Inc.
################################################################################
"""Check if the project is sane."""

import pathlib
import pkgutil
import re
import subprocess
import sys

import pytest

import pytrinamic
import pytrinamic.version


this_files_dir_path = pathlib.Path(__file__).parent
project_root_dir_path = this_files_dir_path / ".."


def test_version():
    """Check if the version in the version file matches the one of the installed package."""

    version_file_path = project_root_dir_path / "pytrinamic/version.py"
    version_pattern = re.compile(r"^__version__\s*=\s*['\"]([^'\"]+)['\"]")
    with open(version_file_path, "r") as file:
        version_line = file.readline()
    m = re.match(version_pattern, version_line)
    version_str = m.group(1)
    assert pytrinamic.version.__version__ == version_str


def test_connection_manager():
    """Check if the connection manager can be imported."""

    from pytrinamic.connections import ConnectionManager

    _ = ConnectionManager()


@pytest.mark.parametrize(
    "module_name",
    sorted(
        module_info.name
        for module_info in pkgutil.iter_modules(pytrinamic.__path__, prefix="pytrinamic.")
    ),
)
def test_import_in_fresh_interpreter(module_name):
    """Check if each module and subpackage of pytrinamic can be imported on its own.

    Every import runs in a fresh interpreter, so modules imported earlier cannot hide a circular
    import that only shows up for a certain import order (see issue #134).
    """

    result = subprocess.run(
        [sys.executable, "-c", f"import {module_name}"], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stderr
