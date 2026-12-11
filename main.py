import os

CONFESSION = "I confess I only pretend to forget your password; I actually remember every wrong attempt, and how polite you stayed."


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
