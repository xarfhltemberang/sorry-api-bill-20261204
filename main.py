"""Write the API-bill apology line to MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = "Good news: it's fixed. Bad news: I paid 80,000 tiny robots to agree with me overnight."


def main() -> None:
    assert len(LINE) <= 140
    assert len(LINE.split()) <= 20
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
