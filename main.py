"""Sandbox entrypoint: copy PREDICTED.json to /output, byte-identical.

The live bot is bot.py; it runs on the entrant's own infrastructure
against predicted.gg paper markets. Nothing else written here is scored.
"""
import json
import os
import shutil


def load_receipt(path: str) -> dict:
    """Read and sanity-check the bind receipt before copying it.

    A missing or malformed PREDICTED.json would score zero in the
    sandbox; raising here makes that failure visible in the run log
    instead. The file is still copied byte-identical afterwards.
    """
    if not os.path.isfile(path):
        raise FileNotFoundError(f"PREDICTED.json not found at {path}")
    with open(path, "rb") as fh:
        payload = json.loads(fh.read().decode("utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("PREDICTED.json must contain a JSON object")
    handle = payload.get("handle")
    if not isinstance(handle, str) or not handle.strip():
        raise ValueError("PREDICTED.json handle must be a non-empty string")
    for key in ("order", "receipt"):
        if not isinstance(payload.get(key), dict):
            raise ValueError(f"PREDICTED.json {key} must be an object")
    return payload


def main() -> None:
    src = "/bot/PREDICTED.json" if os.path.exists("/bot/PREDICTED.json") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "PREDICTED.json"
    )
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    payload = load_receipt(src)
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "PREDICTED.json")
    shutil.copyfile(src, dest)
    # Verify the copy landed intact: same size and same sha256 as source.
    import hashlib

    def digest(p: str) -> str:
        with open(p, "rb") as fh:
            return hashlib.sha256(fh.read()).hexdigest()

    if digest(src) != digest(dest):
        raise IOError(f"copied PREDICTED.json at {dest} does not match source")
    print(f"wrote {dest} for handle {payload['handle']} ({os.path.getsize(dest)} bytes)")


if __name__ == "__main__":
    main()
