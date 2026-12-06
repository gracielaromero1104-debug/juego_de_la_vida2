"""Pruebas del catálogo de figuras clásicas."""

from __future__ import annotations

import unittest

from juego_vida.patterns import (
    CATEGORY_ORDER,
    PATTERNS,
    board_with_pattern,
    demo_board,
    ordered_patterns,
)


class PatternCatalogTests(unittest.TestCase):
    def test_catalog_has_all_categories(self) -> None:
        categories = {pattern.category for pattern in PATTERNS.values()}
        self.assertEqual(categories, set(CATEGORY_ORDER))

    def test_pattern_keys_and_dimensions_are_consistent(self) -> None:
        for key, pattern in PATTERNS.items():
            with self.subTest(pattern=key):
                self.assertEqual(pattern.key, key)
                self.assertEqual(len(pattern.cells), pattern.population)
                self.assertEqual(
                    pattern.height,
                    max(row for row, _ in pattern.cells) + 1,
                )
                self.assertEqual(
                    pattern.width,
                    max(col for _, col in pattern.cells) + 1,
                )
                self.assertEqual(
                    len(set(pattern.cells)),
                    len(pattern.cells),
                )

    def test_ordered_patterns_group_by_category(self) -> None:
        order = [pattern.category for pattern in ordered_patterns()]
        indexes = [CATEGORY_ORDER.index(category) for category in order]
        self.assertEqual(indexes, sorted(indexes))

    def test_pulsar_has_period_three(self) -> None:
        board = board_with_pattern(40, 40, PATTERNS["pulsar"])
        once = board.step()
        twice = once.step()
        thrice = twice.step()
        self.assertNotEqual(once.alive, board.alive)
        self.assertNotEqual(twice.alive, board.alive)
        self.assertEqual(thrice.alive, board.alive)

    def test_every_pattern_fits_on_the_default_board(self) -> None:
        for key, pattern in PATTERNS.items():
            with self.subTest(pattern=key):
                self.assertLessEqual(pattern.width, 40)
                self.assertLessEqual(pattern.height, 40)
                board = board_with_pattern(40, 40, pattern)
                self.assertEqual(board.population, pattern.population)

    def test_demo_board_has_expected_scene(self) -> None:
        board = demo_board(40, 40)
        pulsar = PATTERNS["pulsar"]
        self.assertGreaterEqual(board.population, pulsar.population)
        self.assertLess(board.population, 40 * 40)


if __name__ == "__main__":
    unittest.main()
