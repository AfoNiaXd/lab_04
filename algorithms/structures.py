class PriorityQueue:
    def __init__(self):
        self._items = []

    def push(self, value, priority: int) -> None:
        self._items.append((priority, value))

    def _find_min(self) -> int:
        min_index = 0

        for i in range(1, len(self._items)):
            if self._items[i][0] < self._items[min_index][0]:
                min_index = i

        return min_index

    def pop(self):
        if not self:
            raise IndexError("Извлечение из пустой очереди")

        return self._items.pop(self._find_min())[1]

    def peek(self):
        if not self:
            raise IndexError("Просмотр элемента пустой очереди")

        return self._items[self._find_min()][1]

    def __len__(self) -> int:
        return len(self._items)

    def __bool__(self) -> bool:
        return bool(self._items)