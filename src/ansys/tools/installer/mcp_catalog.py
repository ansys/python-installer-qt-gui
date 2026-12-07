# Copyright (C) 2023 - 2026 Synopsys, Inc. and ANSYS, Inc. All rights reserved.
# SPDX-License-Identifier: MIT
#
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""Verified product contracts for the public PyAnsys MCP servers.

Keep CLI differences here rather than assuming all servers share the common MCP
launcher. See the repository links and ``doc/source/mcp.rst`` before updating.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class McpProduct:
    """Describe a product's package, launcher and supported transports."""

    key: str
    name: str
    package: str
    description: str
    http_flags: tuple[str, str] | None = ("--http-host", "--http-port")
    connect_flag: str = ""
    machine_flag: str = "--ip"
    product_port: int = 0
    console_script: str = ""
    is_bundle: bool = False
    port_flag: str = "--port"

    @property
    def launcher(self):
        """Return the published console-script name, if the package runs a server."""
        return None if self.is_bundle else self.console_script or self.package

    @property
    def repository(self):
        """Return the official source repository."""
        return f"https://github.com/ansys/{self.key}-mcp"

    @property
    def documentation(self):
        """Return the official installation guide used to verify this contract."""
        if self.is_bundle:
            return "https://pypi.org/project/pyansys-mcp/"
        if self.key == "pyansys-geometry":
            return "https://geometry-mcp.docs.pyansys.com/"
        product = self.package.removeprefix("ansys-").removesuffix("-mcp")
        return f"https://{product}-mcp.docs.pyansys.com/version/stable/getting_started/installation.html"


PRODUCTS = (
    McpProduct(
        "pyaedt",
        "PyAEDT MCP",
        "ansys-aedt-mcp",
        "Electronics Desktop: HFSS, Maxwell, Icepak, Q3D and circuit workflows.",
        connect_flag="--connect",
        machine_flag="--machine",
        product_port=50051,
    ),
    McpProduct(
        "pymechanical",
        "PyMechanical MCP",
        "ansys-mechanical-mcp",
        "Mechanical: remote sessions, models, analyses, scripts and results.",
        connect_flag="--connect-on-startup",
        product_port=10000,
    ),
    McpProduct(
        "pyfluent",
        "PyFluent MCP",
        "ansys-fluent-mcp",
        "Fluent: CFD solver sessions, setup, execution and post-processing.",
        http_flags=("--host", "--port"),
    ),
    McpProduct(
        "pymapdl",
        "PyMAPDL MCP",
        "ansys-mapdl-mcp",
        "Mechanical APDL: sessions, modeling, solving, files and results.",
        connect_flag="--connect-on-startup",
        product_port=50052,
    ),
    McpProduct(
        "pylumerical",
        "PyLumerical MCP",
        "ansys-lumerical-mcp",
        "Lumerical: FDTD, MODE, DEVICE and INTERCONNECT sessions. Stdio only.",
        http_flags=None,
    ),
    McpProduct(
        "pycfx",
        "PyCFX MCP",
        "ansys-cfx-mcp",
        "CFX: solver sessions and CFD simulation workflows.",
        http_flags=("--host", "--port"),
    ),
    McpProduct(
        "pyansys-geometry",
        "PyAnsys Geometry MCP",
        "ansys-geometry-mcp",
        "Geometry: create, inspect, and modify CAD models. Requires a Geometry service.",
        connect_flag="--connect-to-existing-service",
        machine_flag="--geometry-host",
        product_port=50051,
        console_script="pyansys-geometry-mcp",
        port_flag="--geometry-port",
    ),
    McpProduct(
        "pyansys",
        "PyAnsys MCP (metapackage)",
        "pyansys-mcp",
        "Install a bundle of MCP servers at versions selected by the metapackage.",
        http_flags=None,
        is_bundle=True,
    ),
)

PRODUCT_BY_KEY = {product.key: product for product in PRODUCTS}
