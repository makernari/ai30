import json
from pathlib import Path

path = Path(__file__).parent / "fixtures" / "post_1.json"
with open(path, encoding="utf-8") as f:
    data = json.load(f)
print("인터넷 없이 읽음:", data["id"], data["title"][:20])
