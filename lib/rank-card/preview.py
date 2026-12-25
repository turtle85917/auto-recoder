"""예제 3개를 생성한다. 실제 풀이 저장소와 API는 사용하지 않는다."""

from pathlib import Path

if __package__:
  from .rank_card import render
else:
  from rank_card import render


def main() -> None:
  out = Path(__file__).resolve().parent / "examples"
  for name, tier, rating, solved, delta in [
    ("gold-up", 15, 1536, 642, 12),
    ("gold-flat", 15, 1536, 642, 0),
    ("platinum-down", 16, 1645, 678, -3),
  ]:
    svg = render(
      handle="tory2040",
      tier_id=tier,
      rating=rating,
      solved_count=solved,
      class_level=4,
      current_streak=12,
      day="2026-12-25",
      rating_delta=delta,
      tier_dir=out / "tiers",
    )
    (out / f"{name}.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
  main()
