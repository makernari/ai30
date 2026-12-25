from pathlib import Path

here = Path(__file__).parent
notes = here / "notes.txt"
with open(notes, "w", encoding="utf-8") as f:
    for sign in ["양자리", "게자리", "물병자리"]:
        f.write(f"{sign}\n")
with open(notes, encoding="utf-8") as f:
    print(f.read().splitlines())
