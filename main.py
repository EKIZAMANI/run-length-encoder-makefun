"""Run-length encode one line of lowercase letters, as fast as possible.

The grader mounts a single case file at /input/<id>.in and expects the
encoding at /output/<id>.out with the same <id>. For local process-driver
grading the directories come from MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR,
falling back to /input and /output. The output directory is created if
needed.

Method, chosen from a 16 KiB sample of the line (the choice never affects
the answer, only the speed):

- Every run of length one (the alternating / alphabet tests): the answer
  is the line with a "1" after every letter, built by two C-speed slice
  assignments into a bytearray. A full check with a big-integer XOR mask
  (byte i of ``n ^ (n >> 8)`` is nonzero exactly at run starts) confirms
  that no run is longer before this path is taken.
- Very long runs on average (a single 900,000-letter run): the same XOR
  mask gives the run starts, ``itertools.compress`` picks the run letters
  and splitting the mask gives the run lengths, all in C loops.
- Everything else: one Python loop over the bytes, appending a
  precomputed ``letter+count`` bytes object per run from a small table
  (counts up to 18, which covers the short runs of the mixed tests);
  longer runs fall back to formatting the count, via the IndexError the
  table lookup raises, so the common path carries no length test.
"""

import os
from itertools import compress

# _TABLE[letter][count] is the encoded run, for counts 1..18.
_TABLE = [None] * 128
for _letter in range(97, 123):
    _TABLE[_letter] = [None] + [
        bytes((_letter,)) + str(_count).encode() for _count in range(1, 19)
    ]

# Maps a mask byte to 0 if it is zero (inside a run) and 1 otherwise
# (the first byte of a run).
_MASK_TABLE = b"\x00" + b"\x01" * 255


def _mask(data):
    """One byte per input byte: 1 at each run start, 0 inside a run."""
    number = int.from_bytes(data, "big")
    return (number ^ (number >> 8)).to_bytes(len(data), "big").translate(
        _MASK_TABLE
    )


def _encode_long_runs(data):
    mask = _mask(data)
    pieces = mask.split(b"\x01")
    del pieces[0]  # empty piece before the first run start
    table = _TABLE
    return b"".join(
        [
            table[letter][length]
            if (length := len(piece) + 1) < 19
            else bytes((letter,)) + str(length).encode()
            for letter, piece in zip(compress(data, mask), pieces)
        ]
    )


def _encode(data):
    if len(data) >= 8192:
        sample = data[:16384]
        runs = _mask(sample).count(1)
        if runs == len(sample):
            # No repeated letter in the sample: check the whole line.
            if _mask(data).count(1) == len(data):
                out = bytearray(2 * len(data))
                out[::2] = data
                out[1::2] = b"1" * len(data)
                return bytes(out)
        elif runs * 8 < len(sample):
            # Average run longer than 8 in the sample.
            if runs == 1 and data.count(data[:1]) == len(data):
                # The whole line is one run.
                return data[:1] + str(len(data)).encode()
            return _encode_long_runs(data)

    parts = []
    append = parts.append
    table = _TABLE
    previous = data[0]
    count = 1
    for letter in data[1:]:
        if letter == previous:
            count += 1
        else:
            try:
                append(table[previous][count])
            except IndexError:
                append(bytes((previous,)) + str(count).encode())
            previous = letter
            count = 1
    try:
        append(table[previous][count])
    except IndexError:
        append(bytes((previous,)) + str(count).encode())
    return b"".join(parts)


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    if not names:
        names = os.listdir(input_dir)
    case = sorted(names)[0]
    stem = case[:-3] if case.endswith(".in") else case

    with open(os.path.join(input_dir, case), "rb") as handle:
        data = handle.read().rstrip(b"\r\n")

    answer = _encode(data) if data else b""

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "wb") as handle:
        handle.write(answer)
        handle.write(b"\n")


if __name__ == "__main__":
    main()
