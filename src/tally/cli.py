"""The command of the tally pipeline."""

import argparse
from pathlib import Path

from tally.count import count_lines


def build_parser():
    """Return the parser, with one subcommand per stage."""
    parser = argparse.ArgumentParser(prog="tally")
    stages = parser.add_subparsers(dest="stage", required=True)
    count = stages.add_parser("count", help="count the lines of each input")
    count.add_argument("--inputs", type=Path, required=True)
    count.add_argument("--outputs", type=Path, required=True)
    return parser


def main(argv=None):
    """Run the chosen stage and return 0."""
    arguments = build_parser().parse_args(argv)
    count_lines(arguments.inputs, arguments.outputs)
    return 0
