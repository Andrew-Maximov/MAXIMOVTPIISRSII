# -*- coding: utf-8 -*-
import pytest
from src.Types import DataType
from src.GoodStudentsCounter import GoodStudentsCounter


class TestGoodStudentsCounter:

    @pytest.fixture()
    def input_data(self) -> tuple[DataType, int]:
        data: DataType = {
            "Абрамов Петр Сергеевич": [
                ("математика", 80),
                ("русский язык", 76),
                ("программирование", 100),
            ],
            "Петров Игорь Владимирович": [
                ("математика", 61),
                ("русский язык", 80),
                ("программирование", 78),
                ("литература", 97),
            ],
            "Сидоров Иван Алексеевич": [
                ("математика", 90),
                ("русский язык", 85),
            ],
        }
        expected_count: int = 2
        return data, expected_count

    @pytest.fixture()
    def no_good_students_data(self) -> DataType:
        return {
            "Смирнов Алексей Олегович": [
                ("математика", 75),
                ("физика", 95),
            ],
            "Кузнецов Дмитрий Сергеевич": [
                ("история", 60),
                ("литература", 70),
            ],
        }

    def test_init(self, input_data: tuple[DataType, int]) -> None:
        counter = GoodStudentsCounter(input_data[0])
        assert counter.data == input_data[0]
        assert counter.count == 0

    def test_calc(self, input_data: tuple[DataType, int]) -> None:
        counter = GoodStudentsCounter(input_data[0])
        assert counter.calc() == input_data[1]

    def test_calc_zero(self, no_good_students_data: DataType) -> None:
        counter = GoodStudentsCounter(no_good_students_data)
        assert counter.calc() == 0

    def test_print_count(
        self, input_data: tuple[DataType, int], capsys
    ) -> None:
        counter = GoodStudentsCounter(input_data[0])
        counter.calc()
        counter.print_count()
        captured = capsys.readouterr()
        assert captured.out.strip() == "Количество студентов-хорошистов: 2"
