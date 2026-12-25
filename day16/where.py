from pathlib import Path

print("지금 터미널 위치(작업 폴더):")
print(Path.cwd())
print("이 파일이 있는 폴더:")
print(Path(__file__).parent)
print("상대 경로 day16/today.txt의 절대 경로:")
print(Path("day16/today.txt").resolve())
