import argparse
import json
from pathlib import Path
import sys

from . import scan


def main():
    parser = argparse.ArgumentParser(description="Check the timing of a local WebVTT file.")
    parser.add_argument("file", type=Path)
    parser.add_argument("--require-text", action="store_true", help="flag cues without a text payload")
    args = parser.parse_args()
    try:
        issues = scan(args.file.read_text(encoding="utf-8-sig"), args.require_text)
    except (OSError, UnicodeError):
        print("Could not read the UTF-8 WebVTT file.", file=sys.stderr)
        return 2
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2
    print(json.dumps(issues, indent=2))
    return int(bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())
