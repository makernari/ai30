import json
from pathlib import Path
import httpx

folder = Path(__file__).parent / "fixtures"
folder.mkdir(exist_ok=True)
response = httpx.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
response.raise_for_status()
path = folder / "post_1.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(response.json(), f, ensure_ascii=False, indent=2)
print("저장:", path.name)
