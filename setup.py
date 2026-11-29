from __future__ import annotations

from setuptools import setup

# bumped with daily cron in bump.yml based on upstream release
__version__ = "7.28.0"

setup(
    version=__version__,
    install_requires=[f"openapi-generator-cli[jdk4py]=={__version__}"],
)
