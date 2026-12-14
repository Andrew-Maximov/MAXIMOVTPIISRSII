# -*- coding: utf-8 -*-
from src.Types import DataType


class GoodStudentsCounter:

    def __init__(self, data: DataType) -> None:
        self.data: DataType = data
        self.count: int = 0

    def calc(self) -> int:
        self.count = 0
        for subjects in self.data.values():
            if subjects and all(score >= 76 for _, score in subjects):
                self.count += 1
        return self.count

    def print_count(self) -> None:
        print(f"Количество студентов-хорошистов: {self.count}")
