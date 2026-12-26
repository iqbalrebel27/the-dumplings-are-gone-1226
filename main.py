"""The Dumplings Are Gone — a one-liner about typing dots, silence, and dinner."""

import os
from pathlib import Path

LINE = "she typed for 4 minutes then vanished, so i ate the dumplings i was saving for our 'we need to talk' dinner"


def output_dirs():
    # Prefer the judge-provided directory; fall back gracefully for local runs.
    seen = []
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output", "."):
        if candidate and candidate not in seen:
            seen.append(candidate)
    return seen


def main():
    for directory in output_dirs():
        try:
            path = Path(directory)
            path.mkdir(parents=True, exist_ok=True)
            (path / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
