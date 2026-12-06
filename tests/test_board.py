"""Pruebas del motor del Juego de la Vida."""

from __future__ import annotations

import random
import unittest

from juego_vida.board import Board
from juego_vida.patterns import PATTERNS, board_with_pattern


class BoardRulesTests(unittest.TestCase):
    def test_empty_board_stays_empty(self) -> None:
        board = Board.empty(10, 12)
        self.assertEqual(board.step(), board)

    def test_block_is_stable(self) -> None:
        board = board_with_pattern(10, 10, PATTERNS["block"])
        self.assertEqual(board.step().alive, board.alive)

    def test_blinker_has_period_two(self) -> None:
        board = board_with_pattern(10, 10, PATTERNS["blinker"])
        once = board.step()
        twice = once.step()
        self.assertNotEqual(once.alive, board.alive)
        self.assertEqual(twice.alive, board.alive)

    def test_glider_moves_diagonally_after_four_generations(self) -> None:
        board = board_with_pattern(20, 20, PATTERNS["glider"])
        after = board
        for _ in range(4):
            after = after.step()

        shifted = {(row + 1, col + 1) for row, col in board.alive}
        self.assertEqual(after.alive, shifted)

    def test_lwss_moves_horizontally_after_four_generations(self) -> None:
        board = board_with_pattern(20, 20, PATTERNS["lwss"])
        after = board
        for _ in range(4):
            after = after.step()

        shifted = {(row, col + 2) for row, col in board.alive}
        self.assertEqual(after.alive, shifted)

    def test_toroidal_edges_keep_a_glider_alive(self) -> None:
        # Un planeador junto al borde conserva su población si el mundo es
        # toroidal; con bordes finitos perdería una célula.
        board = Board.empty(10, 10).stamp(PATTERNS["glider"].cells, 7, 7)
        self.assertEqual(board.step(wrap=True).population, 5)
        self.assertEqual(board.step(wrap=False).population, 4)


class BoardConstructionTests(unittest.TestCase):
    def test_grid_round_trip(self) -> None:
        board = board_with_pattern(15, 15, PATTERNS["pulsar"])
        self.assertEqual(Board.from_grid(board.to_grid()).alive, board.alive)

    def test_ragged_grid_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            Board.from_grid([[1, 0], [1]])

    def test_invalid_coordinates_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            Board(3, 3, frozenset({(3, 1)}))

    def test_stamp_clips_outside_cells(self) -> None:
        board = Board.empty(4, 4).stamp(((0, 0), (1, 1)), 3, 3)
        self.assertEqual(board.alive, frozenset({(3, 3)}))

    def test_toggle_returns_a_new_board(self) -> None:
        original = Board.empty(5, 5)
        toggled = original.toggle(2, 2)
        self.assertEqual(original.population, 0)
        self.assertEqual(toggled.population, 1)
        self.assertEqual(toggled.toggle(2, 2).population, 0)

    def test_random_board_respects_density_bounds(self) -> None:
        self.assertTrue(Board.random(10, 10, density=0).is_empty)
        self.assertEqual(Board.random(10, 10, density=1).population, 100)
        with self.assertRaises(ValueError):
            Board.random(10, 10, density=1.1)

    def test_random_board_is_reproducible_with_a_seed(self) -> None:
        first = Board.random(12, 12, density=0.3, rng=random.Random(7))
        second = Board.random(12, 12, density=0.3, rng=random.Random(7))
        self.assertEqual(first, second)

    def test_population_and_empty_flags(self) -> None:
        board = Board.empty(4, 4)
        self.assertTrue(board.is_empty)
        self.assertEqual(board.population, 0)
        self.assertFalse(board.toggle(0, 0).is_empty)


if __name__ == "__main__":
    unittest.main()
