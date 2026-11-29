from __future__ import annotations

from setuptools import setup

# kept out of pyproject.toml so renovate leaves it to bump-openapi-generator.yml
VERSION = "7.28.0"

setup(version=VERSION, install_requires=[f"openapi-generator-cli[jdk4py]=={VERSION}"])
