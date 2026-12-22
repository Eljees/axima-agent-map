"""Find callers and callees without running the indexed Python code."""

import sys
from pathlib import Path
from tempfile import TemporaryDirectory

# Import from the checkout when running this file directly.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ast_index import ASTIndex


SAMPLE = """def square(n):
    return n * n

def area(side):
    return square(side)
"""


def main():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "shapes.py"
        path.write_text(SAMPLE, encoding="utf-8")
        index = ASTIndex()
        result = index.index_file(str(path))
        if result["status"] != "ok":
            raise SystemExit(result["message"])

        print("Symbols:", result["symbols"])
        print("Callers of square:", index.get_callers("square"))
        print("Callees of area:", index.get_callees("area"))


if __name__ == "__main__":
    main()
