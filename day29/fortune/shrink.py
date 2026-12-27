from pathlib import Path
from PIL import Image, ImageOps

HERE = Path(__file__).parent
CREAM = (251, 243, 228)  # 화면 배경색 #FBF3E4
(HERE / "web" / "img").mkdir(parents=True, exist_ok=True)

def shrink(name, size, edge):
    picture = Image.open(HERE / "docs" / f"{name}.png").convert("RGB")
    small = ImageOps.fit(picture, size, bleed=edge)  # edge: 가장자리를 잘라 낼 비율
    top = small.crop((0, 0, size[0], 12)).resize((1, 1))  # 그림 맨 위 띠의 평균 색
    table = []
    for now, want in zip(top.getpixel((0, 0)), CREAM):  # 바탕을 화면 배경색에 맞추기
        table += [min(255, round(v * want / now)) for v in range(256)]
    small.point(table).save(HERE / "web" / "img" / f"{name}.jpg", quality=88)
    print(name, picture.size, "→", small.size)

shrink("cover", (1200, 630), 0)
shrink("zodiac", (1152, 864), 0.03)
