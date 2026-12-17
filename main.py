import os
from pathlib import Path


ENTRY = (
    "By 2030, smart dog collars will fact-check those big sad eyes "
    "with “Last fed 11 minutes ago.”"
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
