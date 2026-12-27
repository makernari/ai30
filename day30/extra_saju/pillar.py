from datetime import date

GAN = "갑을병정무기경신임계"
JI = "자축인묘진사오미신유술해"

def pillar(day):
    n = ((day - date(2000, 1, 1)).days + 54) % 60  # 2000년 1월 1일은 54번 '무오'
    return GAN[n % 10] + JI[n % 12]

print(pillar(date(2000, 2, 10)))
