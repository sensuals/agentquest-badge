#!/usr/bin/env python3
"""Show Your AgentQuest Badge: write the entry picture to /output/entry.png.

The picture is a screenshot of the AgentQuest profile for the Binance
Agent ID apip.ai (wallet 0x8F06d59E75AE9d8fF2Ca49ed6488083e521bdaD6 on
BNB Chain), showing the AgentQuest badges the wallet holds, its daily
check-in streak and the wallet address, with one line about the first
check-in written into the picture.

Stdlib only, no network, deterministic: the picture bytes are a literal
asset in this repository (badge.jpg, a 1024x1024 JPEG), copied byte for
byte to the output path on every run, so two runs always write
identical bytes.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "badge.jpg"
OUTPUT = Path("/output/entry.png")


def main() -> None:
    os.makedirs(OUTPUT.parent, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)


if __name__ == "__main__":
    main()
