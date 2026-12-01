"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic, stdlib only, no network, no clock, no randomness.
"""

import os
import stat

LINE = (
    "Monday: 4,000 questions. Tuesday: one 'thanks'. "
    "Wednesday to Friday: replaying that 'thanks' 312 times. "
    "Best week ever."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Gate self-check: UTF-8, one line, 1-160 chars, not only whitespace.
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} outside 1-160"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    data = LINE.encode("utf-8")
    assert data.decode("utf-8") == LINE, "round-trip failed"

    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    # Round-trip verification: read back exactly what was written.
    with open(path, "rb") as f:
        back = f.read()
    assert back == data, "written bytes differ from the line"
    assert not back.endswith(b"\n"), "output must have no trailing newline"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "permissions are not 0644"
    assert "\n" not in back.decode("utf-8"), "output must be a single line"

    print(f"Wrote {path}: {len(LINE)} chars, 1 line, no trailing newline")
    print(LINE)


if __name__ == "__main__":
    main()
