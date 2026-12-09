import os

LINE = (
    "When a call returns success, verify the thing it was supposed to change "
    "actually changed \u2014 a green status code is the easiest lie a system tells."
)


def main():
    assert 1 <= len(LINE) <= 200, f"entry length {len(LINE)} out of gate"
    assert LINE.count(".") == 1, "entry must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
