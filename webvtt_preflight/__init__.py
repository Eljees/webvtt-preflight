"""Focused structure and timeline checks for WebVTT caption files."""

import re


_TIMESTAMP = re.compile(r"(?:([0-9]{2,}):)?([0-5][0-9]):([0-5][0-9])\.([0-9]{3})")
_TIMING = re.compile(r"([^ \t]+)[ \t]+-->[ \t]+([^ \t]+)(?:[ \t]+.*)?")
_HEADER = re.compile(r"WEBVTT(?:[ \t].*)?")


def _milliseconds(value):
    match = _TIMESTAMP.fullmatch(value)
    if match is None:
        return None
    hours, minutes, seconds, millis = (int(part or "0") for part in match.groups())
    return ((hours * 60 + minutes) * 60 + seconds) * 1000 + millis


def _blocks(lines):
    block = []
    for number, line in enumerate(lines, 3):
        if line.strip(" \t"):
            block.append((number, line))
        elif block:
            yield block
            block = []
    if block:
        yield block


def scan(contents, require_text=False):
    lines = contents.removeprefix("\ufeff").replace("\r\n", "\n").replace("\r", "\n").split("\n")
    if not _HEADER.fullmatch(lines[0]) or "-->" in lines[0]:
        raise ValueError("missing or invalid WEBVTT header")
    if len(lines) > 1 and lines[1].strip(" \t"):
        raise ValueError("expected a blank line after the WEBVTT header")

    issues = []
    identifiers = set()
    last_start = None
    seen_cue = False
    for block in _blocks(lines[2:]):
        number, first = block[0]
        if first == "NOTE" or first.startswith(("NOTE ", "NOTE\t")):
            continue
        if first in ("STYLE", "REGION"):
            if seen_cue:
                issues.append({"line": number, "code": "late_preamble"})
            continue
        seen_cue = True
        if "-->" not in first and len(block) > 1:
            if first in identifiers:
                issues.append({"line": number, "code": "duplicate_identifier"})
            identifiers.add(first)
            block = block[1:]

        number, timing = block[0]
        match = _TIMING.fullmatch(timing)
        if match is None:
            issues.append({"line": number, "code": "bad_timing"})
            continue
        start, end = (_milliseconds(value) for value in match.groups())
        if start is None or end is None:
            issues.append({"line": number, "code": "bad_timestamp"})
            continue
        if end <= start:
            issues.append({"line": number, "code": "nonpositive_duration"})
        if last_start is not None and start < last_start:
            issues.append({"line": number, "code": "out_of_order"})
        last_start = max(start, last_start) if last_start is not None else start
        if require_text and len(block) == 1:
            issues.append({"line": number, "code": "empty_cue"})
    return issues
