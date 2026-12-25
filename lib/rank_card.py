"""하이픈이 포함된 랭크 카드 폴더를 앱의 일반 import 문에 연결한다."""

from importlib import import_module

render = import_module(".rank-card.rank_card", package=__package__).render

__all__ = ["render"]
