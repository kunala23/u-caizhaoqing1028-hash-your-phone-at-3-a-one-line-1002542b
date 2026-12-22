import os

LAST_WORDS = (
    "Tell my charger I loved her, tell the group chat nothing, "
    "and whatever you do, do not open the camera to check if I look dead."
)


def write_entry():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        stale = os.path.join(output_dir, name)
        if os.path.isfile(stale):
            os.remove(stale)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as fh:
        fh.write(LAST_WORDS + "\n")
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    write_entry()
