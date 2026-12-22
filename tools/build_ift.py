"""Build the experimental IFT package from the released three-axis TTF."""

from pathlib import Path
import argparse, hashlib, io, struct, subprocess
from fontTools.ttLib.woff2 import WOFF2DirectoryEntry


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalize(path):
    raw = path.read_bytes()
    stream = io.BytesIO(raw)
    stream.seek(48)
    assert raw[28:48] == bytes(20)
    for _ in range(struct.unpack_from(">H", raw, 12)[0]):
        WOFF2DirectoryEntry().fromFile(stream)
    end = stream.tell() + struct.unpack_from(">I", raw, 20)[0]
    assert 0 <= len(raw) - end <= 3
    path.write_bytes(raw[:end] + bytes(len(raw) - end))
    print("Normalized base", sha(path))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("source", "plan", "encoder", "output"):
        parser.add_argument(arg, type=Path)
    a = parser.parse_args()
    assert (
        sha(a.source)
        == "59fd1071e0b1e042289877e67ed39d0cb83692befb77c6adeec1e0074e8c010a"
    )
    assert (
        sha(a.plan)
        == "2673bfab486a89da7121af546b302e6fd8621db421d7df131ffa7b2e1c3ee7a2"
    )
    a.output.mkdir(parents=True, exist_ok=False)
    subprocess.run(
        [
            a.encoder,
            "--input_font=" + str(a.source),
            "--plan=" + str(a.plan),
            "--output_path=" + str(a.output) + "/",
            "--output_font=base.woff2",
        ],
        check=True,
    )
    normalize(a.output / "base.woff2")
