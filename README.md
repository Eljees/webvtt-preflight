# WebVTT Preflight

[Português](README.pt-BR.md)

Check the structure and timeline of local WebVTT captions before publishing a video. Report physical line numbers for malformed timestamps, nonpositive duration, out-of-order starts, and duplicate cue identifiers.

## Quick start

Run from the repository root with Python 3.9 or later.

```bash
python3 -m webvtt_preflight examples/captions.vtt
```

Provide one UTF-8 WebVTT file. The CLI accepts a BOM and LF, CRLF, or CR line endings, and handles NOTE blocks plus STYLE and REGION preambles. It supports legally overlapping cues. Add `--require-text` to flag cues that have no text payload.

The exit status is 0 when there are no findings, 1 when there are findings, and 2 for unreadable files or bad headers. The JSON output contains lines and finding codes. A review with the video is still required to judge synchronization, text accuracy and accessibility. Cue setting syntax and markup are outside these checks.

## Contributing

Choose a [beginner task](https://github.com/henrivalle/webvtt-preflight/contribute) and use a small synthetic file to show the expected result. [Contributing guide](CONTRIBUTING.md) · [MIT license](LICENSE)

## References

[W3C WebVTT draft](https://www.w3.org/TR/webvtt1/) · [W3C caption accessibility guidance](https://www.w3.org/WAI/WCAG22/Understanding/captions-prerecorded.html)
