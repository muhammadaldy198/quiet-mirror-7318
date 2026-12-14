"""Write one bathroom-mirror note to the entry output file."""
import os
from pathlib import Path

LINE = "Your ring made another break for the drain. Rescued it off the sink edge and re-proposed. It said yes, obviously. Stuck with me x"


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes((LINE + "\n").encode("utf-8"))
    print(LINE)


if __name__ == "__main__":
    main()
