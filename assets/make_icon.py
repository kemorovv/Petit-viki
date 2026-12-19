from pathlib import Path
from struct import pack

source = Path(__file__).resolve().parent / "icon.png"
target = source.with_suffix(".ico")
data = source.read_bytes()
if data[:8] != b"\x89PNG\r\n\x1a\n":
    raise SystemExit("Expected a PNG image")
width = int.from_bytes(data[16:20], "big")
height = int.from_bytes(data[20:24], "big")
if width > 256 or height > 256:
    raise SystemExit("Windows icon PNG must be 256x256 or smaller")
header = pack("<HHH", 0, 1, 1)
entry = pack("<BBBBHHII", width % 256, height % 256, 0, 0, 1, 32, len(data), 22)
target.write_bytes(header + entry + data)
