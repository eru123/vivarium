from __future__ import annotations

import argparse
import json
import sys

from . import config


def main() -> int:
    parser = argparse.ArgumentParser(prog="soma", description="The soma runtime for Project Vivarium")
    parser.add_argument("--version", action="version", version=f"soma {config.VERSION}")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("serve", help="start the soma server")
    sub.add_parser("status", help="print the soma status")
    sub.add_parser("stop", help="stop the soma")
    args = parser.parse_args()

    if args.command == "serve":
        from .server import Soma

        Soma().serve()
        return 0

    if args.command in ("status", "stop"):
        from .client import SomaClient

        client = SomaClient()
        try:
            client.connect()
            if args.command == "status":
                print(json.dumps(client.invoke("status"), indent=2))
            else:
                client.invoke("stop")
                print("soma stopped")
            return 0
        except Exception as exc:
            print(f"soma is not running: {exc}", file=sys.stderr)
            return 1
        finally:
            client.close()

    parser.print_help()
    return 0
