"""공개 배포(Vercel Python 함수) 진입점. /api/* 만 여기로 오고, 정적 파일(web/)은 Vercel이 직접 내보낸다.

로컬 실행(serve.py)과 같은 Handler를 쓰되, 두 가지만 바꾼다.
- Host 검사: 로컬 서버는 localhost만 받지만(DNS 재바인딩 방지), 공개 배포는 배포 주소로 들어온다.
- 호출 제한 IP: 프록시 뒤라 접속 주소가 프록시다. Vercel이 붙이는 x-forwarded-for의 첫 값을 쓴다.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from server.app import Handler  # noqa: E402


def forwarded_ip(headers, fallback):
    first = (headers.get("x-forwarded-for") or "").split(",")[0].strip()
    return first or (headers.get("x-real-ip") or "").strip() or fallback


class handler(Handler):  # Vercel Python 런타임은 이 이름의 BaseHTTPRequestHandler 하위 클래스를 찾는다
    def host_ok(self):
        return True

    def client_ip(self):
        return forwarded_ip(self.headers, self.client_address[0])
