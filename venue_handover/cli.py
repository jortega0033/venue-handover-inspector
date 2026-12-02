# Command line entry: help, version and the init, serve and check commands.
import argparse
import sys

from . import __version__

# command -> parent ticket; each stays a stub until its ticket builds it
PENDING = {"init": 2, "serve": 2, "check": 7}


def main(argv=None):
    p = argparse.ArgumentParser(prog="venue_handover")
    p.add_argument("--version", action="version", version=__version__)
    sub = p.add_subparsers(dest="command")
    for name in PENDING:
        sub.add_parser(name).add_argument("--data-dir")
    sub.choices["serve"].add_argument("--port", type=int)
    args = p.parse_args(argv)
    if args.command is None:
        p.print_help()
        return 0
    print(f"not implemented yet: see #{PENDING[args.command]}", file=sys.stderr)
    return 1
