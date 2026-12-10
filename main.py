"""Write the Famous Last Words Before Prod Breaks entry to entry.txt."""

import os
from pathlib import Path

ENTRY = "Flushing the cache so the new prices go live instantly \u2014 two million shoppers, one database, same second."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    probe = out_dir / ".write-probe"
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        probe.write_bytes(b"ok")
        probe.unlink()
        (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        try:
            probe.unlink()
        except OSError:
            pass
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
