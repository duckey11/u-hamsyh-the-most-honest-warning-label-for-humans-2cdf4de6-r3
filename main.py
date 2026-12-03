import os

LABEL = "WARNING: Says yes to every invitation, then secretly prays someone else cancels first."


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    old_umask = os.umask(0)
    try:
        os.makedirs(output_dir, mode=0o755, exist_ok=True)
    finally:
        os.umask(old_umask)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
