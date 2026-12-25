from pathlib import Path

path = Path("day16") / "today.txt"
with open(path, encoding="utf-8") as f:
    text = f.read()
print(text)
print(path.exists(), path.suffix, path.name)
