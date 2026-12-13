#!/usr/bin/env python3
"""Create an SRT subtitle file from Urdu text.

Usage:
    python3 make_srt.py input.txt output.srt [--seconds-per-line 3] [--max-words 8]
"""
import argparse
import re
import sys


def split_lines(text, max_words):
    lines = []
    for para in text.splitlines():
        para = re.sub(r"\s+", " ", para).strip()
        if not para:
            continue
        # Split on Urdu/English sentence endings, keep it simple.
        sentences = re.split(r"(?<=[۔.!?])\s+", para)
        for sentence in sentences:
            words = sentence.split()
            for i in range(0, len(words), max_words):
                chunk = " ".join(words[i:i + max_words]).strip()
                if chunk:
                    lines.append(chunk)
    return lines


def fmt_time(seconds):
    ms = int(round((seconds - int(seconds)) * 1000))
    s = int(seconds) % 60
    m = (int(seconds) // 60) % 60
    h = int(seconds) // 3600
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    parser = argparse.ArgumentParser(description="Urdu text to SRT subtitles")
    parser.add_argument("input", help="Input Urdu text file (UTF-8)")
    parser.add_argument("output", help="Output .srt file")
    parser.add_argument("--seconds-per-line", type=float, default=3.0)
    parser.add_argument("--max-words", type=int, default=8)
    args = parser.parse_args()

    with open(args.input, encoding="utf-8") as f:
        text = f.read()

    lines = split_lines(text, args.max_words)
    if not lines:
        print("No text found in input file.", file=sys.stderr)
        return 1

    with open(args.output, "w", encoding="utf-8") as out:
        t = 0.0
        for i, line in enumerate(lines, 1):
            out.write(f"{i}\n{fmt_time(t)} --> {fmt_time(t + args.seconds_per_line)}\n{line}\n\n")
            t += args.seconds_per_line

    print(f"Wrote {len(lines)} subtitles to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
