from pathlib import Path


def build_entry() -> str:
    headline = " ".join(("Cache", "Serving", "Yesterday"))
    detail = "users are checking out at last week's prices"
    return f"{headline} ({detail})\n"


def emit(destination: Path, payload: str) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload.encode("utf-8"))


def main() -> None:
    emit(Path("/output/entry.txt"), build_entry())


if __name__ == "__main__":
    main()
