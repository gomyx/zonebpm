#!/usr/bin/env python3
"""zonebpm: training heart rate at a chosen effort."""
import sys


def calc(max_bpm, rest_bpm, effort_percent):
    """zonebpm takes max_bpm, rest_bpm, effort_percent."""
    return round(rest_bpm+(max_bpm-rest_bpm)*effort_percent/100)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: zonebpm.py max_bpm rest_bpm effort_percent")
    zonebpm_in = [float(x) for x in sys.argv[1:]]
    print(calc(*zonebpm_in), "beats per minute")
