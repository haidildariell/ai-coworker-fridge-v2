import os

LINE = "The AI dated every leftover in the fridge, ate Dave's yogurt, and labeled the empty cup: \"Expired: Dave.\""


def _write_line(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    for target in targets:
        try:
            _write_line(target)
            return
        except OSError:
            continue
    with open("entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
