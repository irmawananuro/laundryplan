# === Stage 15: Постраничный вывод ===
# Project: LaundryPlan
from dataclasses import dataclass

PAGE_SIZE_DEFAULT = 20


@dataclass
class PaginationParams:
    page: int = 1
    page_size: int = PAGE_SIZE_DEFAULT

    def __post_init__(self):
        if self.page < 1:
            self.page = 1
        if self.page_size < 1:
            self.page_size = PAGE_SIZE_DEFAULT
        if self.page_size > 1000:
            self.page_size = 1000

    @property
    def offset(self) -> int:
        return (self.page - 1) * self.page_size


class LaundryPagination:
    def __init__(self, items, page: int = 1, page_size: int = PAGE_SIZE_DEFAULT):
        self._items = list(items)
        self._params = PaginationParams(page=page, page_size=page_size)

    @property
    def total(self) -> int:
        return len(self._items)

    @property
    def total_pages(self) -> int:
        return max(1, (self.total + self._params.page_size - 1) // self._params.page_size)

    def page_items(self):
        start = self._params.offset
        end = start + self._params.page_size
        return self._items[start:end]

    def has_next(self) -> bool:
        return self._params.page < self.total_pages

    def has_prev(self) -> bool:
        return self._params.page > 1

    def get_page(self, page: int) -> list:
        self._params.page = page
        return self.page_items()


def paginate_loads(loadings, page: int = 1, page_size: int = PAGE_SIZE_DEFAULT):
    return LaundryPagination(loadings, page=page, page_size=page_size)
