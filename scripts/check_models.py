"""쓰고 있는 NVIDIA 무료 모델이 아직 제공 목록에 있는지 확인한다.

2026-11-28에 쓰던 모델 세 개가 예고 없이 목록에서 사라져 번역이 404로 멈췄다.
저장소 루트에서 `python -m scripts.check_models` 로 실행한다. 매일 돌려, 같은 일이 생기면 사용자보다 먼저 알 수 있게 한다.
API 키가 필요 없는 공개 목록(/v1/models)만 읽는다. 목록에 있어도 실제로는
응답하지 않는 모델이 있으므로(2026-10-07 실측), 이 검사는 '사라짐'만 잡는다.
"""
import json
import sys
import urllib.request

from server.config import FALLBACK_MODELS

MODELS_URL = "https://integrate.api.nvidia.com/v1/models"
STATUS_URL = "https://onetryesen.vercel.app/api/status"


def fetch_json(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "OneTryEsEn-model-check"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def missing_models(wanted, available):
    """wanted 중 available 에 없는 모델을 순서대로 돌려준다(중복 제거)."""
    seen, out = set(), []
    for m in wanted:
        if m and m not in seen and m not in available:
            out.append(m)
        seen.add(m)
    return out


def main():
    available = {m["id"] for m in fetch_json(MODELS_URL)["data"]}
    wanted = list(FALLBACK_MODELS)
    try:
        # 배포에서 NVIDIA_MODEL 로 맨 앞 모델을 바꿨을 수 있어, 실제로 쓰는 모델도 함께 본다
        deployed = fetch_json(STATUS_URL).get("model", "")
        wanted.insert(0, deployed)
    except Exception as e:  # 배포 사이트가 잠깐 안 열려도 목록 검사는 계속한다
        print("배포 사이트 상태를 읽지 못함: %s" % e)
    gone = missing_models(wanted, available)
    for m in dict.fromkeys(w for w in wanted if w):
        print("%s %s" % ("없음" if m in gone else "있음", m))
    if gone:
        print("\n목록에서 사라진 모델이 있습니다. server/config.py 의 FALLBACK_MODELS 를 바꾸세요.")
        print("지금 제공 중인 모델: python serve.py --list-models")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
