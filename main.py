#!/usr/bin/env python3
"""steal-a-brainrot-menu-2026 helper (build plain)."""
import argparse
import json
from pathlib import Path

BUILD = "sy6a-474994"
TOPICS = ['core', 'utils', 'misc']


def diff_keys(left: dict, right: dict) -> set:
    return set(left) ^ set(right)

if __name__ == "__main__":
    import sys
    src = sys.argv[1] if len(sys.argv) > 1 else "data.txt"
    print(BUILD, len(parse_report(Path(src))))
# page-sy6a-474994
