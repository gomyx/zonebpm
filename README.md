# zonebpm

Clock page CLK2612251330A, published 2026-12-25 13:30 UTC.

Two runners with the same top pulse can need quite different targets if one rests much slower.

Here the training heart rate at a chosen effort is worked out by `zonebpm.py`, plain Python 3 from top to bottom.

## As a module

To reuse the sum, import `calc` from `zonebpm`; no unit text is attached:

```python
>>> from zonebpm import calc
>>> calc(185.0, 62.0, 70.0)
148
```

## Run it

One call of `zonebpm` looks like this:

```sh
python3 zonebpm.py 185 62 70
```

The reply from `zonebpm` is:

```
148 beats per minute
```

Pass max_bpm, rest_bpm, effort_percent, in that sequence, each as a number.

## Source

Nothing is hidden; this is the complete `zonebpm.py`:

```python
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
```
## About the numbers

This is the heart rate reserve method often named after Karvonen. A measured maximum is far better than any age based guess, and it is no medical advice.

## Sample calls

Here is `zonebpm` at a shell prompt, one call per grid row.

```console
$ python3 zonebpm.py 170 48 70
133 beats per minute
$ python3 zonebpm.py 170 55 70
136 beats per minute
$ python3 zonebpm.py 170 62 70
138 beats per minute
$ python3 zonebpm.py 170 70 70
140 beats per minute
$ python3 zonebpm.py 170 80 70
143 beats per minute
$ python3 zonebpm.py 180 48 70
140 beats per minute
$ python3 zonebpm.py 180 55 70
142 beats per minute
$ python3 zonebpm.py 180 62 70
145 beats per minute
$ python3 zonebpm.py 180 70 70
147 beats per minute
$ python3 zonebpm.py 180 80 70
150 beats per minute
$ python3 zonebpm.py 185 48 70
144 beats per minute
$ python3 zonebpm.py 185 55 70
146 beats per minute
$ python3 zonebpm.py 185 62 70
148 beats per minute
$ python3 zonebpm.py 185 70 70
150 beats per minute
$ python3 zonebpm.py 185 80 70
154 beats per minute
$ python3 zonebpm.py 190 48 70
147 beats per minute
$ python3 zonebpm.py 190 55 70
150 beats per minute
$ python3 zonebpm.py 190 62 70
152 beats per minute
$ python3 zonebpm.py 190 70 70
154 beats per minute
$ python3 zonebpm.py 190 80 70
157 beats per minute
$ python3 zonebpm.py 200 48 70
154 beats per minute
$ python3 zonebpm.py 200 55 70
156 beats per minute
$ python3 zonebpm.py 200 62 70
159 beats per minute
$ python3 zonebpm.py 200 70 70
161 beats per minute
$ python3 zonebpm.py 200 80 70
164 beats per minute
```

## Table

These figures came out of `zonebpm.py` itself, holding effort_percent at 70.

| max_bpm | rest_bpm | zonebpm says |
|---|---|---|
| 170 | 48 | 133 beats per minute |
| 170 | 55 | 136 beats per minute |
| 170 | 62 | 138 beats per minute |
| 170 | 70 | 140 beats per minute |
| 170 | 80 | 143 beats per minute |
| 180 | 48 | 140 beats per minute |
| 180 | 55 | 142 beats per minute |
| 180 | 62 | 145 beats per minute |
| 180 | 70 | 147 beats per minute |
| 180 | 80 | 150 beats per minute |
| 185 | 48 | 144 beats per minute |
| 185 | 55 | 146 beats per minute |
| 185 | 62 | 148 beats per minute |
| 185 | 70 | 150 beats per minute |
| 185 | 80 | 154 beats per minute |
| 190 | 48 | 147 beats per minute |
| 190 | 55 | 150 beats per minute |
| 190 | 62 | 152 beats per minute |
| 190 | 70 | 154 beats per minute |
| 190 | 80 | 157 beats per minute |
| 200 | 48 | 154 beats per minute |
| 200 | 55 | 156 beats per minute |
| 200 | 62 | 159 beats per minute |
| 200 | 70 | 161 beats per minute |
| 200 | 80 | 164 beats per minute |

## What it does not do

`zonebpm` reads its arguments, prints one line and stops. Nothing is saved and no connection is made. A wrong argument count shows the usage text; a word where a number belongs raises ValueError.

