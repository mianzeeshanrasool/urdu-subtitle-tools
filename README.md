# Urdu Subtitle Tools

Simple, free tools to help create Urdu subtitles for short videos, reels and clips.

## Why
Many Urdu video creators add subtitles by hand, line by line. These small scripts
split Urdu text into short subtitle lines and generate a standard `.srt` file
that works in CapCut, Premiere Pro, DaVinci Resolve and YouTube.

## Usage
```bash
python3 make_srt.py input.txt output.srt --seconds-per-line 3
```
- `input.txt` — your Urdu text, one paragraph or sentence per line.
- `output.srt` — generated subtitle file with timings.
- `--seconds-per-line` — how long each subtitle stays on screen (default 3).

## Features
- Splits long Urdu sentences into readable short lines
- Removes extra spaces and blank lines
- Standard SRT output, UTF-8 encoded
- No dependencies — Python 3 standard library only

## License
MIT — free to use, share and improve.
