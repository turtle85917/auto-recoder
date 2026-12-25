"""임시 배지를 사용해 리소스 선택과 출력 형식을 검증한다."""

import base64
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

if __package__:
  from .rank_card import ASSETS, FLOORS, render
else:
  from rank_card import ASSETS, FLOORS, render


class RankCardTests(unittest.TestCase):
  def setUp(self) -> None:
    temp = TemporaryDirectory()
    self.addCleanup(temp.cleanup)
    self.dir = Path(temp.name)
    for i in range(1, 32):
      (self.dir / f"t{i:02}.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
    self.inputs = dict(
      handle="a&b",
      tier_id=15,
      rating=1536,
      solved_count=642,
      class_level=4,
      current_streak=12,
      day="2026-12-25",
      rating_delta=12,
      tier_dir=self.dir,
    )

  def card(self, **kw:object) -> str:
    return render(**(self.inputs | kw))

  def test_each_background(self) -> None:
    groups = ("bronze", "silver", "gold", "platinum", "diamond", "ruby", "master")
    for idx, low in enumerate(FLOORS):
      card = ET.fromstring(self.card(tier_id=idx + 1, rating=low))
      images = card.findall(".//{http://www.w3.org/2000/svg}image")
      self.assertEqual(len(images), 2)
      sources = [n.get("{http://www.w3.org/1999/xlink}href") for n in images]
      self.assertTrue(all(s.startswith("data:image/") for s in sources))
      self.assertEqual(
        base64.b64decode(sources[0].split(",")[1]),
        (ASSETS / "backgrounds" / f"{groups[idx // 5]}.png").read_bytes(),
      )

  def test_boundary(self) -> None:
    self.assertIn("68%", self.card())
    self.assertIn("64 pts", self.card())
    self.assertIn("Platinum V", self.card())
    self.assertIn("99%", self.card(rating=1599))
    self.assertIn(">0%", self.card(rating=1600, tier_id=16))
    self.assertIn("Highest tier", self.card(rating=3000, tier_id=31))
    self.assertIn("100%", self.card(rating=3070, tier_id=31))

  def test_delta(self) -> None:
    self.assertIn("▲ 12", self.card())
    self.assertIn("▼ 3", self.card(rating_delta=-3))
    self.assertIn("Updated 2026.12.25", self.card())
    self.assertIn("a&amp;b", self.card())
    for delta in [None, 0]:
      self.assertNotRegex(self.card(rating_delta=delta), "[▲▼]")

  def test_reject_inconsistent_inputs(self) -> None:
    for kwargs in [
      dict(tier_id=0),
      dict(tier_id=32),
      dict(day="2026-12-00"),
      dict(rating=1600),
      dict(rating_delta=1.5),
    ]:
      with self.assertRaises(ValueError):
        self.card(**kwargs)
    (self.dir / "t15.svg").unlink()
    with self.assertRaises(FileNotFoundError):
      self.card()


if __name__ == "__main__":
  unittest.main()
