import subprocess
import sys
from pathlib import Path

ENTRY = Path("/output/entry.txt")
EXPECTED = (
    "One bent whisker, a 4:07 a.m. throat alarm by my pillow, "
    "then he steals my warm sock drawer."
)


def test_gate():
    subprocess.run([sys.executable, "main.py"], check=True)
    raw = ENTRY.read_bytes()
    text = raw.decode("utf-8")
    assert text == EXPECTED + "\n"
    assert text.count("\n") == 1
    assert 1 <= len(text.strip()) <= 200
    assert text.strip()
    assert len(text.strip()) == 92
    assert len(raw) == 93
