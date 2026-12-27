"""Sandbox entrypoint: copy PREDICTED.json to /output, byte-identical.

The live bot is bot.py; it runs on the entrant's own infrastructure
against predicted.gg paper markets. Nothing else written here is scored.
"""
import os
import shutil


def main() -> None:
    src = "/bot/PREDICTED.json" if os.path.exists("/bot/PREDICTED.json") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "PREDICTED.json"
    )
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "PREDICTED.json"))


if __name__ == "__main__":
    main()
