import sys
from json import dumps
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))

    from app.main import app

    output_path = ROOT.parent / "frontend" / "openapi.json"
    output_path.write_text(
        dumps(app.openapi(), indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
