"""AI stocks or Bitcoin, one year out: one line to /output/entry.txt."""
import os

LINE = (
    "Bitcoin wins the next year: AI stocks must earn their valuations every "
    "quarter, while Bitcoin only has to stay scarce while governments keep "
    "printing the alternative."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, "line must fit the 180-character gate"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
