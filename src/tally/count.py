"""The stage that counts the lines of each input file."""


def count_lines(inputs, outputs):
    """Write counts.csv under outputs, one row per text file under inputs."""
    files = sorted(inputs.glob("*.txt"))
    if not files:
        raise FileNotFoundError(f"No .txt file is under {inputs}.")
    outputs.mkdir(parents=True, exist_ok=True)
    rows = ["file,lines"]
    for path in files:
        lines = path.read_text(encoding="utf-8").splitlines()
        rows.append(f"{path.name},{len(lines)}")
    target = outputs / "counts.csv"
    text = "\n".join(rows) + "\n"
    target.write_text(text, encoding="utf-8", newline="\n")
    return target
