"""Serve the Geometry startup RPCs on loopback for the published MCP smoke test."""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys

from ansys.api.discovery.v1.commands import (
    application_pb2,
    application_pb2_grpc,
    communication_pb2,
    communication_pb2_grpc,
)
from ansys.api.discovery.v1.commonenums_pb2 import BACKENDTYPE_CORE_SERVICE_WINDOWS
import grpc
from grpc_health.v1 import health, health_pb2_grpc


class GeometryStartupService(
    application_pb2_grpc.ApplicationServicer,
    communication_pb2_grpc.CommunicationServicer,
):
    """Provide health and version responses without a licensed solver."""

    def GetBackend(self, request, context):
        """Return a supported test backend version."""
        return application_pb2.GetBackendResponse(
            type=BACKENDTYPE_CORE_SERVICE_WINDOWS,
            version=application_pb2.VersionIdentifier(
                major_release=26, minor_release=2
            ),
        )

    def Health(self, request, context):
        """Respond to the Geometry client health probe."""
        return communication_pb2.HealthResponse(message="I am healthy!")


def main(port_file):
    """Run the fixture until the parent closes its input pipe."""
    with ThreadPoolExecutor(max_workers=2) as pool:
        server = grpc.server(pool)
        service = GeometryStartupService()
        application_pb2_grpc.add_ApplicationServicer_to_server(service, server)
        communication_pb2_grpc.add_CommunicationServicer_to_server(service, server)
        health_pb2_grpc.add_HealthServicer_to_server(health.HealthServicer(), server)
        port = server.add_insecure_port("127.0.0.1:0")
        server.start()
        try:
            port_file.write_text(str(port), encoding="ascii")
            sys.stdin.read()
        finally:
            server.stop(0).wait()


if __name__ == "__main__":
    main(Path(sys.argv[1]))
