"""Change one byte in a downloaded archive without changing its size."""

import sys
from pathlib import Path

archive = next(Path(sys.argv[1]).glob("sl_*.deb"))
with archive.open("r+b") as package:
    package.seek(-1, 2)
    byte = package.read(1)
    package.seek(-1, 2)
    package.write(bytes([byte[0] ^ 1]))
