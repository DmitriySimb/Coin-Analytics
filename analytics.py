#!/usr/bin/env python3

import logging
import os
from random import randint

import config


os.makedirs(config.LOG_DIR, exist_ok=True)

logging.basicConfig(
    filename=config.LOG_FILE,
    level=logging.INFO,
    filemode="w",
    format="%(asctime)s %(message)s",
)

logger = logging.getLogger(__name__)


class Research:
    def __init__(self, path: str) -> None:
        self.path = path

    def file_reader(self, has_header: bool = True) -> list[list[int]]:
        logger.info("Reading file: %s", self.path)

        with open(self.path, "r") as file:
            lines = file.read().splitlines()

        if not lines:
            raise Exception("Empty file")

        if has_header:
            self._validate_header(lines[0])
            data_lines = lines[1:]
        else:
            data_lines = lines

        data = self._parse_data(data_lines)

        logger.info("File successfully parsed: %s rows", len(data))
        return data

    def _validate_header(self, header: str) -> None:
        if header != "head,tail":
            raise Exception("Invalid header")

    def _parse_data(self, lines: list[str]) -> list[list[int]]:
        data: list[list[int]] = []

        for line in lines:
            values = line.split(",")

            if len(values) != 2:
                raise Exception("Invalid file structure")

            if values not in [["0", "1"], ["1", "0"]]:
                raise Exception("Invalid data")

            data.append([int(values[0]), int(values[1])])

        return data

    class Calculations:
        def __init__(self, data: list[list[int]]) -> None:
            self.data = data

        def counts(self) -> tuple[int, int]:
            logger.info("Calculating counts of heads and tails")

            heads = sum(row[0] for row in self.data)
            tails = sum(row[1] for row in self.data)

            logger.info("Counts calculated: heads=%s, tails=%s", heads, tails)
            return heads, tails

        def fractions(self, heads: int, tails: int) -> tuple[float, float]:
            logger.info("Calculating fractions")

            total = heads + tails

            if total == 0:
                raise Exception("Cannot calculate fractions for empty data")

            heads_fraction = heads / total
            tails_fraction = tails / total

            logger.info(
                "Fractions calculated: heads=%.4f, tails=%.4f",
                heads_fraction,
                tails_fraction,
            )

            return heads_fraction, tails_fraction

    class Analytics(Calculations):
        def predict_random(self, steps: int) -> list[list[int]]:
            logger.info("Predicting %s random observations", steps)

            predictions: list[list[int]] = []

            for _ in range(steps):
                head = randint(0, 1)
                tail = 1 - head
                predictions.append([head, tail])

            logger.info("Random prediction result: %s", predictions)
            return predictions

        def predict_last(self) -> list[int]:
            logger.info("Getting last observation")

            if not self.data:
                raise Exception("No data available")

            last_observation = self.data[-1]
            logger.info("Last observation: %s", last_observation)

            return last_observation

        def save_file(self, data: str, path: str) -> None:
            logger.info("Saving file: %s", path)

            os.makedirs(os.path.dirname(path), exist_ok=True)

            with open(path, "w") as file:
                file.write(data)

            logger.info("File successfully saved")
