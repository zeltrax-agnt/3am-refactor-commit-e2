import os

LINE = (
    "Replaced the login check with a comment that just says 'trust' at 3 a.m.; "
    "sign-in is instant now for everyone, including people we have never met."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
