# SPDX-FileCopyrightText: 2026 Nexus AMR, Inc.
#
# SPDX-License-Identifier: MIT

"""Top-level package for InOrbit pudu_open_platform Connector."""

from importlib import metadata

__author__ = """InOrbit Inc."""
__email__ = "argenis@nexusamr.com"
# Read the installed package version from metadata
try:
    __version__ = metadata.version("pudu-open-platform-connector")
except metadata.PackageNotFoundError:
    __version__ = "unknown"
