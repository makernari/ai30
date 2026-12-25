from http import HTTPStatus

for code in [200, 201, 400, 404, 429, 500]:
    print(code, HTTPStatus(code).phrase)
