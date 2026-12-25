# Auto Recoder

백준 풀이 테스트, 해결 기록, GitHub 업로드를 돕는 개인용 Windows 데스크톱 앱이다. Python으로 개발하고 exe로 빌드한다. 사용자와 한국어로 소통한다.

## 폴더와 저장소

이 문서는 `D:\baekjoon\auto-recoder\AGENTS.md`에 둔다. 예시의 드라이브 문자를 코드에 고정하지 않는다. `auto-recoder`는 `baekjoon` 안에 있는 별도 Git 저장소다. 각 폴더에 자체 `.git`이 있다.

| 경로 | 용도 |
| --- | --- |
| `baekjoon/` | 풀이 저장소 루트. 문제 폴더, 풀이 README, 결과 SVG가 있는 곳 |
| `baekjoon/{문제번호}/index.{cpp,c,js}` | 사용자가 작성한 풀이 파일 |
| `baekjoon/assets/tiers/` | 문제 아이콘과 사용자 배지를 참조할 로컬 폴더 |
| `baekjoon/assets/profile.svg` | 풀이 README가 참조하는 최종 카드 |
| `baekjoon/auto-recoder/` | 앱 저장소 루트. 앱의 README와 AGENTS.md가 있는 곳 |
| `auto-recoder/lib/rank-card/` | 기존 렌더러, 템플릿, 배경, 예제와 단위 테스트 |
| `auto-recoder/lib/rank_card.py` | 하이픈이 포함된 폴더를 일반 Python import 문에 연결하는 모듈 |

- 개발 환경에서 앱 루트의 부모 폴더를 풀이 저장소 후보로 사용한다. 실행 파일을 다른 곳으로 옮긴 경우 사용자가 선택한 경로를 사용한다. 실행 위치나 패키징 임시 디렉터리에 의존하지 않는다.
- 풀이 Git 명령은 항상 `git -C <풀이 저장소 루트> …`로 실행한다. `rev-parse --show-toplevel` 결과가 지정한 풀이 루트와 일치하고 앱 저장소와 다른지 확인한다. 확인 실패 시 쓰기 작업을 중단한다.
- 풀이 저장소에서 숫자로만 된 직속 문제 폴더만 탐색한다. 앱 폴더 전체를 풀이 저장소에서 제외한다. 필요한 경우 상위 저장소의 로컬 제외 파일 `.git/info/exclude`에 `/auto-recoder/`를 등록하는 방법을 안내한다. 앱을 서브모듈로 추가하거나 기존 추적 상태를 임의로 변경하지 않는다.
- 개발과 검증에는 복사한 README, 중첩된 임시 Git 저장소, 가짜 API 응답을 사용한다. 개발 중 실제 풀이 파일이나 Git 상태를 변경하거나 원격으로 전송하지 않는다.
- UI, 로컬 실행, API, 카드 생성, README 갱신, Git 작업을 독립적으로 검증할 수 있게 한다. 기존 렌더러를 재사용하고 별도 DB나 서버를 추가하지 않는다.

## Python 코드 스타일

- 들여쓰기는 공백 2칸으로 통일한다. 탭을 섞지 않는다.
- 클래스는 `PascalCase`, 함수·메서드·변수·일반 모듈은 `snake_case`, 상수와 Enum 멤버는 `UPPER_SNAKE_CASE`로 쓴다. 외부 API의 원래 키는 연동 부분에서 유지한다.
- 함수의 매개변수와 반환값에 타입을 표기한다. 타입 힌트와 딕셔너리에서 콜론 바로 뒤에 공백을 두지 않는다. 예를 들어 `def load_card(path:Path) -> str:`와 `{"rating":rating}`처럼 쓴다.
- 조건문에는 불필요한 괄호를 추가하지 않는다. `if ready:`와 `for item in items:`처럼 쓰고 조건 전체에 괄호가 필요하면 `if(...):`처럼 붙인다.
- 호출 인자가 3개 이상이고 하나라도 표현식 길이가 20자 이상이면 여는 괄호 다음부터 한 줄에 한 인자씩 배치한다. 마지막 인자에도 쉼표를 붙이고 닫는 괄호는 별도 줄에 둔다.
- 메서드를 3회 이상 연속 호출할 때는 전체를 괄호로 감싸고 줄을 나눈다. 의미 없이 한 번 쓰는 임시 변수는 줄인다. 여러 번 쓰는 값이나 의미를 분명히 하는 중간 계산은 이름을 붙인다.
- 주석과 설명은 한국어로 작성한다. 코드에서 드러나지 않는 이유와 예외를 중심으로 적는다. 자동 포맷으로 프로젝트 전체를 일괄 변경하지 않는다.
- 위 스타일은 앱 Python 소스에 적용한다. 사용자가 작성한 C, C++, JavaScript 풀이 파일은 포맷하거나 수정하지 않는다.

## 사용 흐름

1. 문제 번호와 풀이 파일을 선택한다. `{문제번호}/index.cpp`는 C++14, `index.c`는 C99, `index.js`는 Node.js로 실행한다. 파일이 여러 개면 사용자가 선택한다.
2. 사용자가 직접 입력한 표준 입력과 기대 출력을 케이스별로 테스트한다. 컴파일 오류, 시간 초과, 실행 오류, 출력 차이를 구분하고 실제 출력도 보여 준다. 컴파일 산출물은 임시 폴더에 두고 실행 중 UI가 멈추지 않게 한다.
3. 사용자가 백준에서 직접 제출하고 판정한다. 테스트 통과만으로 해결을 기록하지 않는다. 자동 제출, 채점 추적, 문제 예제 수집을 구현하지 않는다.
4. 사용자가 ‘해결 완료’를 누르면 문제를 기록하고 랭크 카드를 갱신한다. 변경될 경로와 오류를 확인할 수 있게 한다.
5. ‘커밋하기’를 눌렀을 때만 선택한 변경을 커밋하고 풀이 저장소의 현재 브랜치에 설정된 원격 추적 브랜치로 푸시한다.

## 풀이 README

- `baekjoon/README.md`의 `# 문제 풀이 기록`부터 다음 최상위 제목 전까지 날짜를 내림차순으로 정렬한다. 가장 최근 날짜를 맨 위에 둔다. 날짜 형식은 `YYYY/MM/DD`다.
- 기존 기록을 정렬할 때는 날짜 줄과 그 아래의 문제 목록, 메모, 스트릭 프리즈 기록을 한 묶음으로 옮긴다. 날짜 옆 이모지, 들여쓰기, 줄바꿈과 묶음 안의 순서를 보존한다. 날짜 범위는 분리하지 않고 종료일을 기준으로 정렬한다.
- 같은 날짜의 풀이 기록이 있으면 마지막 문제와 그 메모 뒤에 추가한다. 새 날짜는 최신순에 맞는 위치에 삽입한다. 과거 기록을 추가해도 순서를 유지한다. 같은 문제 링크가 이미 있으면 중복 추가하지 않는다. 폴더 목록으로 문서 전체를 다시 만들지 않는다.
- 새 문제는 기존 두 칸 들여쓰기와 12px 아이콘을 유지한다. 난이도는 문제 응답의 `level`을 쓴다. 로컬 문제 아이콘은 풀이 저장소 안의 `assets/tiers/`에서 실제 파일명에 맞춰 상대 경로로 참조한다. 기존 외부 링크를 일괄 교체하지 않는다.
- 랭크 카드는 `# solved.ac 랭크 카드` 안의 기존 이미지 링크 한 개만 `[![solved.ac rank](./assets/profile.svg)](https://solved.ac/profile/{handle})` 형식으로 연결한다. 실제 핸들을 사용한다. 첫 생성 성공 전에는 기존 링크를 유지한다.
- 대상 섹션이 없거나 모호하면 원문을 보존하고 이유를 알린다. 같은 요청을 반복해도 항목이 늘어나지 않아야 한다.

## solved.ac 연동

[공식 API 문서](https://backstage.solved.ac/developer/docs)에서 현재 스키마를 확인한다. 기본 주소는 `https://solved.ac/api/v4`다. `x-client-id`와 `x-client-secret`을 로컬 설정에서 읽는다. 인증 값을 코드, exe, 로그, 예시, SVG, Git에 남기지 않는다.

| 조회 경로 | 사용하는 값 |
| --- | --- |
| `GET /problems/{problemId}` | 문제 난이도 `level` |
| `GET /users/{handle}` | `handle`, `tier`, `rating`, `solvedCount`, `class`, `currentStreak` |
| `GET /users/{handle}/activity/days?from=…&to=…` | 해당 활동일의 `days[].day`와 `days[].ratingDelta` |

- 사용자 티어와 문제 난이도를 구분한다. 공개 프로필의 핸들을 설정값으로 관리한다. API의 티어 표현은 아래 리소스 번호로 변환해서 전달한다.
- 카드의 갱신일은 실제 통계 갱신에 성공한 한국 날짜다. 풀이를 과거 날짜로 기록해도 갱신일을 과거로 바꾸지 않는다. 증감량은 표시할 날짜와 일치하는 활동 행에서만 가져온다.
- `ratingDelta`는 해당 일자의 누적 변동이다. 같은 날 다시 갱신할 때는 새 값으로 교체한다. 이전 커밋과의 차이나 문제 하나의 획득 점수로 해석하지 않는다.
- 날짜가 없거나 활동 조회만 실패하면 증감량을 숨기고 프로필 값으로 갱신할 수 있다. 어제 수치를 가져오지 않는다. 네트워크 오류와 실제 0점은 내부적으로 구별한다.
- 프로필 조회 실패, 티어 누락, 미지원 등급, 리소스 누락, 렌더링 실패 시 기존 카드와 갱신일을 보존한다. 문제 기록은 독립적으로 처리한다. 문제 정보가 없으면 잘못된 난이도를 기록하지 말고 재시도를 제공한다.

## 랭크 카드 연결

앱은 `from lib.rank_card import render`로 기존 함수를 불러온다. 실제 구현 파일은 `lib/rank-card/rank_card.py`다. 하이픈 경로를 읽는 동적 import는 `lib/rank_card.py` 한 곳에 둔다. 중복 렌더러나 전역 `sys.path` 변경을 추가하지 않는다.

기존 ZIP에 연결 모듈이 없으면 `auto-recoder/lib/rank_card.py`에 다음 내용만 추가해도 된다.

```python
from importlib import import_module

render = import_module(".rank-card.rank_card", package=__package__).render
```

호출부에서 API 응답을 변환해 전달한다. `tier_id`는 앞서 확인한 사용자 배지 번호, `update_day`는 갱신 기준 날짜, `rating_delta`는 같은 날짜의 변동량이다. `repo_root`는 상위 풀이 저장소의 검증된 절대 경로다.

```python
from lib.rank_card import render

svg = render(
  handle=profile["handle"],
  tier_id=tier_id,
  rating=profile["rating"],
  solved_count=profile["solvedCount"],
  class_level=profile["class"],
  current_streak=profile["currentStreak"],
  day=update_day.isoformat(),
  rating_delta=rating_delta,
  tier_dir=repo_root / "assets" / "tiers",
)
```

- `render()`는 SVG 문자열만 반환한다. API 호출, README 변경, 결과 파일 저장, Git 업로드는 호출부가 담당한다. 저장할 때는 출력 디렉터리에 임시 파일을 만들고 유효성을 확인한 뒤 `baekjoon/assets/profile.svg`를 원자적으로 교체한다.
- 라이브러리의 `assets/rank-card/`는 렌더러 파일 위치를 기준으로 읽는다. `examples/tiers/`는 미리보기 전용이다. 실제 서비스에서는 풀이 저장소의 `assets/tiers/`에 준비된 배지를 전달한다.
- PyInstaller 사용 시 동적 모듈 `lib.rank-card.rank_card`를 빌드에 포함하고 `lib/rank-card/assets/rank-card/`의 상대 경로를 보존한다. 빌드 후 앱 폴더 밖에서 실행해 로컬 배지와 배경이 표시되는지 확인한다.

## 랭크 카드 디자인

기준 시안은 `lib/rank-card/examples/gold-up.svg`다. 카드 크기는 560×242이며 모서리 반경은 14다. `lib/rank-card/assets/rank-card/`의 `card.svg.tpl`과 `themes.json`이 레이아웃과 색상의 기준이다.

- 위쪽 560×148 영역에만 픽셀 풍경을 깐다. 왼쪽에 어두운 그라데이션을 겹치고 엠블럼, 핸들, 티어명을 배치한다. 나머지 글자와 게이지는 선명하게 유지한다.
- 아래 통계는 Rating, Solved, Class, Streak 순서다. Rating 바로 뒤에 양수는 민트색 `▲ 12`, 음수는 붉은색 `▼ 3`처럼 절댓값으로 표시한다. 0과 미확인은 기호와 숫자를 모두 숨긴다.
- 진행률은 504×7의 둥근 연속 막대로 그린다. 분할 칸을 넣지 않는다. 아래 왼쪽에는 비율과 다음 티어까지 남은 점수, 오른쪽에는 `Updated YYYY.MM.DD`를 둔다.
- [공식 AC 레이팅 표](https://solved.ac/help/stats/ac-rating)의 현재 티어 하한과 다음 티어 하한을 사용한다. 진행률은 두 하한 사이에서 현재 레이팅이 차지하는 비율이다. 승급 전에는 반올림으로 100%가 되지 않게 한다. Master는 100%와 `Highest tier`를 표시한다.
- 예시 데이터, 등급 선택 버튼, 증감량 선택 메뉴를 실제 앱이나 README 카드에 고정하지 않는다.

### 배경 선택

풍경 5종을 등급별 PNG 7개로 준비했다. 원본은 `auto-recoder/lib/rank-card/assets/rank-card/backgrounds/`에 둔다. 같은 등급의 V부터 I까지 같은 파일을 쓴다. Gold II에서 Gold I으로 오르면 배경을 유지하고 Gold I에서 Platinum V로 오르면 배경을 교체한다. 강등도 새 등급을 기준으로 한다.

| 등급 | 배지 번호 | 배경 파일 | 풍경 |
| --- | --- | --- | --- |
| Bronze | 01–05 | `bronze.png` | 해질녘 등대 |
| Silver | 06–10 | `silver.png` | 달빛 아래 등대 |
| Gold | 11–15 | `gold.png` | 노을 지는 산맥 |
| Platinum | 16–20 | `platinum.png` | 오로라와 호수 |
| Diamond | 21–25 | `diamond.png` | 푸른 설산 |
| Ruby | 26–30 | `ruby.png` | 붉은 일식과 성 |
| Master | 31 | `master.png` | 별이 빛나는 성 |

- 배경 파일은 1120×296이며 2배 해상도로 고정했다. 실행 시 풍경을 다시 그리거나 다운로드하지 않는다. exe에 템플릿, 테마 설정, 배경 7개를 포함한다.
- 배지는 실제 세부 티어마다 변경한다. 렌더러의 `tier_dir`은 `t15.svg` 같은 신뢰할 수 있는 로컬 배지 원본이 있는 폴더다. 예시에는 사용자가 제공한 [Gold I](https://cdn.solved.ac/assets/tier/t15.svg)과 [Platinum V](https://cdn.solved.ac/assets/tier/t16.svg)만 포함한다. 다른 등급에 예시 배지를 대신 쓰지 않는다.
- 카드 파일에 배경과 배지를 데이터 URI로 포함한다. 외부 폰트, 로컬 절대 경로, 스크립트에 의존하지 않는다.

## Git 처리

- 커밋 메시지는 `solved: {문제번호}`다. 선택한 풀이 파일, 해당 README 변경, 실제로 갱신한 카드만 포함한다. 새로운 문제 아이콘이 필요하면 그 파일도 명시적으로 표시한다.
- 전체 스테이징과 강제 푸시를 하지 않는다. 기존 스테이징, 다른 문제, 앱 소스, 임시 파일, 관련 없는 README 변경을 섞지 않는다. 같은 경로에서 변경을 안전하게 분리할 수 없으면 상태를 보존하고 충돌을 알린다.
- 기존 미전송 커밋이 있으면 푸시 대상에 포함됨을 미리 표시한다. 푸시가 실패하면 만들어진 커밋을 유지하고 같은 커밋의 전송만 재시도한다.

## 검증

- 앱 루트에서 Python 3.10 이상으로 `python lib/rank-card/preview.py`를 실행하면 모의 데이터로 SVG 3종이 생성된다. `python -m unittest discover -s lib/rank-card -v`로 렌더러를 검증한다. 연결 모듈과 패키지 테스트도 포함한 구성에서는 앱 루트에서 `python -m unittest -v`를 실행한다.
- 앱 통합 시에는 같은 날 재기록, 날짜 경계, 잘못된 티어, 가입 초기 등급, API 장애, 장시간 실행, 기존 Git 스테이징 및 푸시 실패를 별도로 검증한다.
