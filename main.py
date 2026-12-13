#!/usr/bin/env python3
"""Write one home recipe line to entry.txt.

Output directory comes from $MAKEFUN_OUTPUT_DIR, defaulting to /output.
The write is atomic (temp file in the same directory, then rename) and
the resulting file has mode 0644.
"""

import os
import tempfile

LINE = (
    "Mum's red-braised pork belly over steaming rice, wobbling and "
    "lacquered with soy and Shaoxing: caramelise the sugar till amber "
    "before braising \u2014 Dad still pretends he hasn't counted his pieces."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"LINE must be 1-200 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be a single line")
    if not LINE.strip():
        raise ValueError("LINE must not be only whitespace")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")

    fd, temp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, destination)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
