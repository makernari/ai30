import sys

print("Python 버전:", sys.version.split()[0])
print("가상 환경 켜짐:", sys.prefix != sys.base_prefix)
