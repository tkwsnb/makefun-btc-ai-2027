from pathlib import Path

FORECAST_PART = (
    "By end-2027, at least one major exchange will offer capped Bitcoin "
    "sub-accounts for AI agents, yet agents will drive under 5% of spot volume"
)
BOTTLENECK_PART = "custody law, not models, is the bottleneck."
ENTRY_TEXT = "; ".join((FORECAST_PART, BOTTLENECK_PART))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
