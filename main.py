"""One-Line Tech Roast entry runner.

Reads the roast line from entry.txt sitting next to this file and
places an exact copy at $MAKEFUN_OUTPUT_DIR/entry.txt, so the grader
can read the line on its own. Only the Python standard library is
used and nothing touches the network.
"""

import hashlib
import os
import sys


SOURCE_NAME = "entry.txt"
TARGET_NAME = "entry.txt"
MAX_BYTES = 4096


def die(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        die("MAKEFUN_OUTPUT_DIR is not set")

    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, SOURCE_NAME)

    try:
        with open(source_path, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        die("cannot read %s: %s" % (SOURCE_NAME, exc))

    if not raw:
        die("entry.txt is empty")
    if len(raw) > MAX_BYTES:
        die("entry.txt is %d bytes, over the %d byte cap" % (len(raw), MAX_BYTES))

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        die("entry.txt is not valid UTF-8 text")

    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) != 1:
        die("entry.txt must hold exactly one non-blank line, found %d" % len(lines))

    os.makedirs(out_dir, exist_ok=True)
    target_path = os.path.join(out_dir, TARGET_NAME)
    with open(target_path, "wb") as handle:
        handle.write(raw)
    os.chmod(target_path, 0o644)

    with open(target_path, "rb") as handle:
        copied = handle.read()
    if hashlib.sha256(copied).hexdigest() != hashlib.sha256(raw).hexdigest():
        die("copied entry.txt does not match the source byte for byte")

    print("wrote %s (%d bytes)" % (target_path, len(raw)))


if __name__ == "__main__":
    main()
