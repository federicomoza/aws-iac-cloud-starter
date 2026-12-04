"""
Minimal Cloud-Ready HTTP Service
--------------------------------
Zero-dependency Python HTTP service exposing /health and /info endpoints
for AWS ECS / App Runner container deployments.
"""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer


class CloudServiceHandler(BaseHTTPRequestHandler):
    def _send_json(self, status: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path == "/health":
            self._send_json(
                200,
                {
                    "status": "healthy",
                    "timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                },
            )
            return

        if self.path in ("/", "/info"):
            self._send_json(
                200,
                {
                    "service": "aws-iac-cloud-starter",
                    "environment": os.getenv("ENVIRONMENT", "dev"),
                    "region": os.getenv("AWS_REGION", "us-east-1"),
                },
            )
            return

        self._send_json(404, {"error": "Not found"})


def main() -> None:
    port = int(os.getenv("PORT", "8080"))
    server = HTTPServer(("0.0.0.0", port), CloudServiceHandler)
    print(f"[INFO] Cloud service listening on port {port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
