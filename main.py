"""Write one bathroom-mirror note to the entry output file."""
import os
from pathlib import Path

LINE = "Dad, I made your lunch. It's 2 bananas and a drawing of a sandwich. The sandwich is ham, your favourite. Love Mia x"


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes((LINE + "\n").encode("utf-8"))
    print(LINE)


if __name__ == "__main__":
    main()
