# 영어·스페인어·한국어 한 줄 사전

단어나 문장을 **한 번 입력**하면, 입력한 언어를 알아서 판별하고 **영어 · 스페인어 · 한국어 세 언어의 뜻을 한눈에** 보여주는 로컬 웹 도구입니다.
모르는 표현이 나올 때마다 사전·번역 앱을 번갈아 켜던 흐름을 끊지 않으려고 만들었습니다.
공부가 지루하지 않도록 화면은 **픽셀 아트 RPG**처럼 꾸몄고, 검색할 때마다 포켓몬·디지몬이 배틀을 벌입니다.

[![tests](https://github.com/sikomar00/OneTryEsEn/actions/workflows/test.yml/badge.svg)](https://github.com/sikomar00/OneTryEsEn/actions/workflows/test.yml)

![문장 조회 화면](docs/sentence.png)

## 주요 기능

- **한 칸 입력, 세 언어 출력** — EN | ES | KO 카드가 항상 같은 순서로 나란히 나옵니다. 입력 언어는 자동 감지(직접 지정도 가능).
- **문장 요소 대응** — 문장을 의미 단위로 쪼개 세 언어를 **같은 색으로 짝지어** 보여줍니다. 어순이 다른 한국어(동사가 끝에 옴)도 뜻 기준으로 연결되고, 칸에 마우스를 올리면 세 문장에서 동시에 강조됩니다.
- **단어 모드: 사전 + 백과** — 단어 하나를 조회하면 Wiktionary 정의와 Wikipedia 요약·이미지를 함께 보여줍니다. 위키 사진은 도트 아트로 바꿔 보여줍니다.
- **번역 교차 검증** — 모델이 낸 영어 번역이 Wiktionary 정의에 실제로 있는지 대조해 `사전 확인됨` / `찾지 못함`을 표시합니다. (모델이 틀려도 알아챌 수 있게 하려는 장치)
- **내 단어 도감** — 저장, 검색, CSV 내보내기, 발음(브라우저 내장 TTS). 5개 저장할 때마다 레벨이 오릅니다. 데이터는 내 브라우저에만 저장됩니다.
- **배틀 아레나** — 검색 1회마다 `등장 → 싸움 → 승부 → 퇴장`이 한 판씩 진행됩니다. 이긴 쪽은 남아서 연승을 쌓고, 진 쪽은 퇴장합니다. 번역을 기다리는 10~40초를 채워 줍니다.
- **주소로 바로 조회** — `http://localhost:8000/?q=agua` 처럼 열면 자동으로 조회합니다. (`&lang=en|es|ko`로 입력 언어 지정)
- 데스크톱 2열 / 모바일 1열 반응형, `prefers-reduced-motion` 지원.

## 픽셀 테마

![배틀 장면](docs/battle.png)

- **한글 픽셀 폰트** — [Galmuri](https://github.com/quiple/galmuri)(SIL OFL 1.1)를 jsDelivr CDN에서 버전을 고정(2.40.3)해 불러옵니다. 불러오지 못하면 시스템 글꼴로 대체됩니다.
- **밤하늘 배경** — 반짝이는 별, 달, 흘러가는 구름, 불 켜진 마을 실루엣. 모두 코드(`web/js/sky.js`)가 도트 비트맵으로 만들고, 시드가 고정이라 새로고침해도 같은 하늘입니다.
- **RPG 창 UI** — 모서리가 깎인 4px 테두리, 눌리는 버튼, 말풍선 대화창. 글자는 한 자씩 찍히며 나타납니다(스크린리더에는 전체 문장을 한 번에 읽어 줍니다).
- **마스코트 슬라임** — 대기·조회 중·성공·실패에 따라 표정이 바뀌고, 쉬는 동안엔 사용 팁을 말해 줍니다.
- **포켓몬식 전투 화면** — 정보창과 HP바, 대화창, 타격 이펙트.
  - 포켓몬은 1~5세대(649종)의 **애니메이션 픽셀 스프라이트**를 씁니다. 왼쪽은 뒷모습, 오른쪽은 앞모습입니다.
  - 디지몬 일러스트는 **브라우저에서 실시간으로 도트 아트로 변환**합니다. 배경을 지우고, 32색 팔레트로 줄이고, 외곽선을 두릅니다.
  - 위키 사진은 이미지에서 뽑은 24색 팔레트와 약한 디더링으로 변환합니다.
- **도트 그림은 이미지 파일이 아닙니다** — 아이콘과 마스코트는 글자 비트맵(`web/js/pixel.js`, `mascot.js`)을 SVG(`crispEdges`)로 그립니다.
- 팔레트는 [Sweetie-16](https://lospec.com/palette-list/sweetie-16)(GrafxKid, CC0)을 기본으로 합니다.

<details>
<summary>화면 더 보기</summary>

![단어 조회 화면](docs/word.png)

![첫 화면](docs/home.png)

</details>

## 빠른 시작

필요한 것: **Python 3** (3.11에서 개발·테스트했고, 외부 패키지는 없습니다) 과 [NVIDIA API 키](https://build.nvidia.com/) (무료 크레딧).

```bash
git clone https://github.com/sikomar00/OneTryEsEn.git
cd OneTryEsEn
cp .env.example .env        # Windows PowerShell: Copy-Item .env.example .env
# .env 를 열어 NVIDIA_API_KEY=nvapi-... 를 본인 키로 바꾸세요
python serve.py             # Windows 에서 안 되면: py serve.py
```

브라우저가 자동으로 열립니다. (`http://localhost:8000`)

- **키가 없어도** 실행은 됩니다. 이때는 MyMemory 번역으로 대체되며, 문장 대응·예문 같은 기능은 제한됩니다.
- 현재 제공 중인 모델 목록: `python serve.py --list-models`
- 무료 모델은 예고 없이 사라질 수 있어(2026-11-28에 세 개가 한꺼번에 사라짐), 매일 09:00(KST) GitHub Actions가 쓰는 모델이 아직 목록에 있는지 확인합니다(`.github/workflows/model-check.yml`). 사라진 모델이 있으면 작업이 실패해 알림 메일이 옵니다. 직접 확인: `python -m scripts.check_models`
- 모델 지정: `.env`에 `NVIDIA_MODEL=...` (기본 `nvidia/nemotron-3.5-super-vl-120b-a12b`, 실패하면 후보 모델로 자동 전환)

### 같은 와이파이의 다른 사람과 공유

```bash
python serve.py --lan
```

콘솔에 찍힌 `http://192.168.x.x:8000` 주소를 알려주면 됩니다.
Windows 방화벽에서 Python 허용이 필요하고, 학교·학원 같은 공용 와이파이는 기기 간 통신을 막는 경우가 있습니다.

> ⚠️ `--lan`을 켜면 같은 네트워크의 누구나 **내 NVIDIA 키의 쿼터**를 쓰게 됩니다. IP당 분당 16회로 제한하지만 인증은 없으니, 믿을 수 있는 사람들끼리만 쓰세요. 인터넷에 공개하는 용도가 아닙니다.

## 공개 체험판 (Vercel)

포트폴리오에서 바로 써 볼 수 있게 Vercel에도 올렸습니다. 로컬 실행과 같은 서버 코드(`server/`)를 쓰고, 진입점 `api/index.py`만 다릅니다.

- 정적 파일(`web/`)은 Vercel이 직접 내보내고, `/api/*`만 Python 함수가 받습니다(`vercel.json`).
- 공개용으로 따로 발급한 **무료** NVIDIA 키를 씁니다. 과금이 없고, 남용되면 그 키만 폐기합니다.
- 호출 제한은 프록시가 붙여 주는 방문자 IP(`x-forwarded-for`)로 셉니다. 조회는 분당 16회, 위키 조회는 분당 60회입니다. 함수 인스턴스마다 따로 세므로 완벽한 차단은 아닙니다.
- 모델당 대기 시간은 `NVIDIA_TIMEOUT`(초)으로 줄여 함수 시간 한도(90초) 안에 끝나게 했습니다.

## 사용한 API와 모델

| 구분 | 용도 | 키 |
|---|---|---|
| **NVIDIA NIM** (`nemotron-3.5-super-vl-120b-a12b` → `nemotron-3.5-lightning-30b-a3b` → `glm-5.3-flash` 순 폴백) | 번역·언어 감지·예문·문장 대응 | 필요 |
| MyMemory | 키가 없을 때의 대체 번역 | 불필요 |
| Wiktionary REST | 단어 정의, 번역 대조 | 불필요 |
| Wikipedia REST | 명사 요약·이미지 | 불필요 |
| PokeAPI / PokeAPI sprites | 배틀의 포켓몬 이름·애니메이션 스프라이트 | 불필요 |
| digi-api.com | 배틀의 디지몬 이름·그림 | 불필요 |
| jsDelivr (Galmuri) | 픽셀 폰트 | 불필요 |
| Web Speech API | 발음 | 브라우저 내장 |

## 구조와 설계

```
serve.py            실행 진입점 (python serve.py)
server/             로컬 서버 (표준 라이브러리만 사용)
  app.py              HTTP 핸들러·라우팅·정적 파일 서빙(web/ 허용목록)
  config.py           경로·상수·.env 로딩·모델 후보
  nim.py              NVIDIA 호출: 모델 폴백, 번역/문장 대응 프롬프트와 응답 검증
  wiki.py             Wiktionary·Wikipedia 조회
  cache.py            TTL+LRU 캐시 (같은 질의 재조회 시 NVIDIA 재호출 방지)
  limits.py           IP별 호출 제한
web/                프론트엔드 (프레임워크 없는 HTML/CSS + ES 모듈, 빌드 불필요)
  index.html
  css/theme.css       토큰·폰트·밤하늘·도트 창/버튼/말풍선
  css/app.css         헤더·검색창·카드·부가 정보·단어장
  css/arena.css       배틀 아레나
  js/main.js          진입점·이벤트 연결
  js/engines.js       번역 엔진(NVIDIA 프록시 / MyMemory 대체)
  js/render.js        결과 카드 그리기·마스코트 말풍선 상태
  js/extras.js        문장 요소 대응·사전·위키 카드
  js/vocab.js         단어장(localStorage)·레벨·CSV
  js/arena.js         배틀 아레나
  js/pixel.js         도트 비트맵 → SVG, 아이콘, 팔레트
  js/pixelize.js      이미지 → 도트 아트 변환 (배경 제거·팔레트 양자화·디더링·외곽선)
  js/sky.js           밤하늘·언덕·발판 도트 그림 생성
  js/mascot.js        슬라임 마스코트(표정·팁)
  js/fx.js            타자기 효과·별가루
  js/util.js          공용 상수·도우미
tests/              단위·서버 테스트 (외부 네트워크·실제 키 불필요)
docs/               기획서, README 스크린샷
.env.example        환경변수 예시
```

프론트가 ES 모듈이라 `file://`로 `index.html`을 직접 여는 방식은 지원하지 않습니다. 항상 `python serve.py`로 여세요.

### 설계 포인트

- **키는 서버에만** — 브라우저는 NVIDIA를 직접 호출하지 않고 `serve.py`의 `/api/*`만 부릅니다. `.env`는 `.gitignore`로 제외됩니다.
- **모델 폴백 체인** — 404/410, 시간 초과(모델당 30초), 응답 형식 오류가 나면 다음 후보 모델로 넘어갑니다. 모델 목록(`/v1/models`)에 있어도 실제로는 서비스되지 않는 모델이 있어서(직접 측정해 후보를 골랐습니다) 필요한 장치입니다.
- **구조화 출력 + 서버 검증** — 프롬프트로 JSON 스키마를 지정하고 서버가 응답을 검증합니다. 문장 대응은 모델이 돌려준 조각이 **실제 문장의 부분 문자열인지** 확인해, 지어낸 조각은 버립니다.
- **프롬프트 인젝션 방어** — 사용자 입력을 `<text>` 태그로 감싸 "데이터일 뿐 명령이 아님"을 명시합니다.
- **결과 캐시** — 같은 입력을 다시 조회하면 NVIDIA를 다시 부르지 않고 즉시 응답합니다(실측 약 7초 → 3ms). 성공한 결과만 1시간 동안 저장합니다.
- **점진적 렌더링** — 번역을 먼저 보여주고, 사전·문장 대응은 늦게 도착하는 대로 덧붙입니다. 부가 정보가 실패해도 본 결과는 그대로입니다.
- **보안** — 화면의 모든 문자열은 `textContent`로만 삽입(XSS 방지), 외부 이미지는 허용된 도메인만 로드, 서버는 기본 `127.0.0.1`에만 바인딩하고 `web/` 안의 `.html/.css/.js`만 서빙합니다(`.env`·서버 소스·기획서는 404, 경로 탈출 차단).
- **접근성** — 장식(아레나·배경·마스코트)은 `aria-hidden`, 타자 효과는 스크린리더에 전체 문장을 한 번에 전달, `prefers-reduced-motion`이면 애니메이션과 타자 효과를 끕니다.

### 테스트

```bash
python -m unittest discover -s tests -t .
```

모델 폴백·응답 검증·문장 대응 환각 방지·Wiktionary/Wikipedia 해석·캐시·호출 제한은 모의(mock)로,
정적 파일 차단(경로 탈출 포함)·Host 검사·입력 검증·429는 실제 서버를 임시 포트에 띄워 확인합니다.
CI는 이 테스트와 함께 프론트 모듈의 문법 검사, 저장소에 키가 들어갔는지 검사를 돌립니다.

## 한계

- LLM 번역은 완벽하지 않습니다. 예문의 언어별 문장이 서로 어긋나거나 뉘앙스 설명이 부정확할 수 있어 화면에 "참고용"을 표시합니다.
- NVIDIA 무료 티어는 호출당 10~40초가 걸리고, 동시에 몰리면 간헐적으로 실패합니다.
- 문장 대응은 AI가 나눈 결과라 어색할 수 있습니다.
- Wiktionary·Wikipedia는 영어판 기준이라 스페인어·한국어 단어의 정의도 영어로 나옵니다.
- 배틀의 포켓몬은 1~5세대(1~649번)만 나옵니다. 650번부터는 픽셀 스프라이트가 없습니다.
- 디지몬 일러스트·위키 사진의 도트 변환은 근사치라, 복잡한 그림은 뭉개져 보일 수 있습니다.
- 디지몬은 능력치 데이터가 없어 배틀 승패가 무작위입니다. (포켓몬은 종족값 합계에 비례)
- 폰트와 배틀 이미지는 외부에서 불러옵니다. 오프라인이면 폰트는 시스템 글꼴로, 배틀 상대는 "?"로 대체됩니다.
- 입력한 문장은 선택한 엔진(NVIDIA 또는 MyMemory)으로, 단어 하나를 조회하면 그 단어가 Wiktionary·Wikipedia로 전송됩니다.

## 라이선스

[MIT License](LICENSE) © 2026 sikomar00

## 출처와 고지

- 사전·백과 내용: [Wiktionary](https://www.wiktionary.org/), [Wikipedia](https://www.wikipedia.org/) (CC BY-SA)
- 폰트: [Galmuri](https://github.com/quiple/galmuri) (SIL Open Font License 1.1). CDN에서 불러오며 저장소에는 포함하지 않습니다.
- 팔레트: [Sweetie-16](https://lospec.com/palette-list/sweetie-16) (GrafxKid, CC0), [ENDESGA 32](https://lospec.com/palette-list/endesga-32) (ENDESGA)
- 배틀 연출의 이름·그림은 [PokeAPI](https://pokeapi.co/)([스프라이트 저장소](https://github.com/PokeAPI/sprites)), [digi-api.com](https://digi-api.com/)에서 실행 시점에 불러옵니다. 저장소에는 포함하지 않습니다.
- 포켓몬·디지몬은 각 권리자의 상표이며, 이 프로젝트는 공식과 무관한 개인 학습용 프로젝트입니다.
