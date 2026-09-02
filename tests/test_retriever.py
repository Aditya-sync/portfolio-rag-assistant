import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.retriever import retrieve


def test_retrieve_returns_results():
    results = retrieve("What projects has Aditya built?")
    assert len(results) > 0, "Expected at least one retrieved chunk"
    assert all("text" in r and "source" in r for r in results)


if __name__ == "__main__":
    test_retrieve_returns_results()
    print("test_retrieve_returns_results passed.")