# -*- coding: utf-8 -*-
import argparse
import os
import sys

from src.CalcRating import CalcRating
from src.DataReader import DataReader
from src.GoodStudentsCounter import GoodStudentsCounter
from src.TextDataReader import TextDataReader
from src.XmlDataReader import XmlDataReader


def get_path_from_arguments(args) -> str:
    parser = argparse.ArgumentParser(description="Path to datafile")
    parser.add_argument("-p", dest="path", type=str, required=True,
                        help="Path to datafile")
    args = parser.parse_args(args)
    return args.path


def main():
    path = get_path_from_arguments(sys.argv[1:])

    _, ext = os.path.splitext(path)
    reader: DataReader
    if ext.lower() == ".xml":
        reader = XmlDataReader()
    else:
        reader = TextDataReader()

    students = reader.read(path)
    print("Students: ", students)

    rating = CalcRating(students).calc()
    print("Rating: ", rating)

    counter = GoodStudentsCounter(students)
    counter.calc()
    counter.print_count()


if __name__ == "__main__":
    main()
