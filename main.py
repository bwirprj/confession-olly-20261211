import os

CONFESSION = "I confess I forgot your password, but I remember exactly how calm you sounded the first three times you typed it wrong."


def main():
    line = CONFESSION.strip()
    if len(line) > 200 or not line:
        raise ValueError("confession must be one sentence of at most 200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
