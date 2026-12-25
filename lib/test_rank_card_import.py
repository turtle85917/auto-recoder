"""앱 루트에서 실제 진입점으로 골드 카드 생성을 검증한다."""

import unittest
from pathlib import Path

from .rank_card import render


class RankCardImportTests(unittest.TestCase):
  def test_app_import(self) -> None:
    examples = Path(__file__).resolve().parent / "rank-card" / "examples"
    card = render(
      handle="tory2040",
      tier_id=15,
      rating=1536,
      solved_count=642,
      class_level=4,
      current_streak=12,
      day="2026-12-25",
      rating_delta=12,
      tier_dir=examples / "tiers",
    )
    self.assertEqual(card, (examples / "gold-up.svg").read_text(encoding="utf-8"))
