from __future__ import annotations

from setuptools import setup

# bumped with daily cron in bump-openapi-generator.yml based on upstream release
VERSION = "7.28.0"

setup(version=VERSION, install_requires=[f"openapi-generator-cli[jdk4py]=={VERSION}"])
