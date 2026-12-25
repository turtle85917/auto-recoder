"""로컬 리소스와 프로필 값으로 외부 참조가 없는 SVG 문자열을 만든다."""

import json
from base64 import b64encode
from datetime import date
from html import escape
from pathlib import Path
from string import Template

ASSETS = Path(__file__).resolve().parent / "assets" / "rank-card"
GROUPS = ("bronze", "silver", "gold", "platinum", "diamond", "ruby", "master")
DIVISIONS = ("V", "IV", "III", "II", "I")

# t01부터 t31까지의 배지 순서로 정렬한 레이팅 하한이다.
FLOORS = (
  30, 60, 90, 120, 150,
  200, 300, 400, 500, 650,
  800, 950, 1100, 1250, 1400,
  1600, 1750, 1900, 2000, 2100,
  2200, 2300, 2400, 2500, 2600,
  2700, 2800, 2850, 2900, 2950, 3000,
)


def tier_name(index:int) -> str:
  name = GROUPS[index // 5].title()
  return name if index == 30 else f"{name} {DIVISIONS[index % 5]}"


def encoded(path:Path) -> str:
  return b64encode(path.read_bytes()).decode("ascii")


def render(
  *,
  handle:str,
  tier_id:int,
  rating:int,
  solved_count:int,
  class_level:int,
  current_streak:int,
  day:str,
  rating_delta:int | None,
  tier_dir:Path | str,
  assets:Path | str=ASSETS,
) -> str:
  """day는 YYYY-MM-DD, rating_delta는 그 날짜의 누적 변동량이다. 미확인 값은 None을 쓴다."""
  if type(tier_id) is not int or not 1 <= tier_id <= len(FLOORS):
    raise ValueError("지원하지 않는 사용자 티어 번호")
  if not isinstance(handle, str) or not handle.strip() or not handle.isprintable():
    raise ValueError("잘못된 핸들")
  if any(type(v) is not int or v < 0 for v in (rating, solved_count, class_level, current_streak)):
    raise ValueError("잘못된 프로필 수치")
  if rating_delta is not None and type(rating_delta) is not int:
    raise ValueError("잘못된 당일 레이팅 변동량")

  idx = tier_id - 1
  master = tier_id == len(FLOORS)
  if rating < FLOORS[idx] or (not master and rating >= FLOORS[idx + 1]):
    raise ValueError("사용자 티어와 레이팅이 일치하지 않음")

  assets = Path(assets)
  themes = json.loads((assets / "themes.json").read_text(encoding="utf-8"))
  theme = themes[GROUPS[idx // 5]]
  template = Template((assets / "card.svg.tpl").read_text(encoding="utf-8"))

  if master:
    ratio, pct, points, next_name = 1, 100, "", "Highest tier"
    next_color = theme["accent"]
  else:
    floor, ceiling = FLOORS[idx:idx + 2]
    ratio = (rating - floor) / (ceiling - floor)
    pct = min(99, int(ratio * 100 + 0.5))
    left = ceiling - rating
    points = "1 pt" if left == 1 else f"{left} pts"
    next_name = tier_name(idx + 1)
    next_color = themes[GROUPS[(idx + 1) // 5]]["accent"]

  change = rating_delta or 0
  short_handle = handle if len(handle) <= 22 else handle[:21] + "…"
  return template.substitute(
    base=theme["base"],
    start=theme["start"],
    accent=theme["accent"],
    landscape=encoded(assets / theme["background"]),
    badge=encoded(Path(tier_dir) / f"t{tier_id:02}.svg"),
    handle=escape(short_handle),
    size=min(28, 365 // len(short_handle)),
    rank=tier_name(idx).upper(),
    rating=f"{rating:,}",
    delta=("▲ " if change > 0 else "▼ ") + f"{abs(change):,}" if change else "",
    delta_label=f"({change:+d})" if change else "",
    delta_color="#62eab4" if change > 0 else "#ff8194",
    solved=f"{solved_count:,}",
    level=class_level,
    streak=current_streak,
    streak_label=f"{current_streak}d",
    bar_width=f"{504 * ratio:.2f}",
    percent=pct,
    points=points,
    to="" if master else " to ",
    next_name=next_name,
    next_color=next_color,
    updated=date.fromisoformat(day).strftime("%Y.%m.%d"),
  )
