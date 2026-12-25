def kind(code):
    if 200 <= code < 300:
        return "성공"
    if 400 <= code < 500:
        return "요청을 고쳐야 함"
    if 500 <= code < 600:
        return "서버 쪽 문제"
    return "그 밖"

def should_retry(code):
    return code == 429 or code >= 500

if __name__ == "__main__":
    for code in [200, 404, 429, 500]:
        print(code, kind(code), "| 잠시 뒤 다시:", should_retry(code))
