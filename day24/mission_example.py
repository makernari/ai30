from http import HTTPStatus
from kind import kind

for code in [204, 401, 403, 503]:
    print(code, HTTPStatus(code).phrase, "→", kind(code))
