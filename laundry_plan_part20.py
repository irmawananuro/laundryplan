# === Stage 20: Избранное ===
# Project: LaundryPlan
from dataclasses import dataclass, field
from datetime import date
from typing import List


@dataclass
class Loading:
    name: str
    fabric: str
    temperature: int
    day: date
    is_favorite: bool = False

    def toggle_favorite(self) -> None:
        self.is_favorite = not self.is_favorite


class FavoriteManager:
    def __init__(self, loadings: List[Loading]) -> None:
        self._loadings = loadings

    def get_favorites(self) -> List[Loading]:
        return [loading for loading in self._loadings if loading.is_favorite]

    def toggle_favorite(self, loading: Loading) -> None:
        loading.toggle_favorite()

    def remove_favorite(self, loading: Loading) -> None:
        loading.is_favorite = False
