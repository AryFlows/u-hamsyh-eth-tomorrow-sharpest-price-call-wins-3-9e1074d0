import os
from pathlib import Path

ENTRY = (
    "ETH closes tomorrow near $1,422 after a relief bounce stalls. "
    "The -15% flush liquidated leveraged longs, spot bids rebuilt from the $1,263 low, "
    "but ETH/BTC keeps bleeding as BTC relief absorbs the bid and thin Sunday liquidity "
    "starves follow-through into the breakdown shelf. "
    "Sellers defend that first lower high, capping the bounce. "
    "Invalidation: an hourly close above $1,475 reclaims the shelf and proves this wrong."
)


def resolve_output_dir() -> Path:
    """Return the output directory, honoring MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
