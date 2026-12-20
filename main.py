import os

TEXT = (
    "emergency: the thunder is outside again and it knows my name. "
    "also I ate the corner of your tax folder. priorities."
)


def main():
    # Thunder first, tax folder second: a dog's sense of priorities.
    out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
