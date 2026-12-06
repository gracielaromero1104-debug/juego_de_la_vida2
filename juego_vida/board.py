"""Modelo y reglas del Juego de la Vida de Conway.

El tablero es inmutable: cada generación produce una instancia nueva de
``Board``. Esto simplifica el manejo del estado en Streamlit y evita efectos
secundarios inesperados.
"""

from __future__ import annotations

from dataclasses import dataclass
from random import Random
from typing import Iterable, Sequence

Cell = tuple[int, int]
Grid = list[list[int]]

_NEIGHBOR_OFFSETS = tuple(
    (dr, dc)
    for dr in (-1, 0, 1)
    for dc in (-1, 0, 1)
    if (dr, dc) != (0, 0)
)


@dataclass(frozen=True, slots=True)
class Board:
    """Un tablero rectangular con células vivas y muertas.

    Las coordenadas son ``(fila, columna)`` y comienzan en cero.
    """

    rows: int
    cols: int
    alive: frozenset[Cell] = frozenset()

    def __post_init__(self) -> None:
        if self.rows < 1 or self.cols < 1:
            raise ValueError("El tablero debe tener al menos una fila y una columna.")

        out_of_bounds = [
            (row, col)
            for row, col in self.alive
            if not (0 <= row < self.rows and 0 <= col < self.cols)
        ]
        if out_of_bounds:
            raise ValueError(f"Hay células fuera del tablero: {out_of_bounds[:3]}")

    @classmethod
    def empty(cls, rows: int, cols: int) -> "Board":
        """Crea un tablero sin células vivas."""
        return cls(rows=rows, cols=cols, alive=frozenset())

    @classmethod
    def from_grid(cls, grid: Sequence[Sequence[object]]) -> "Board":
        """Construye un tablero a partir de una matriz de ceros y unos."""
        if not grid or not grid[0]:
            raise ValueError("La matriz del tablero está vacía.")

        rows = len(grid)
        cols = len(grid[0])
        if any(len(line) != cols for line in grid):
            raise ValueError("Todas las filas del tablero deben tener el mismo largo.")
        if rows * cols > 100_000:
            raise ValueError("La matriz del tablero es demasiado grande.")

        cells = {
            (row, col)
            for row, line in enumerate(grid)
            for col, value in enumerate(line)
            if bool(value)
        }
        return cls(rows=rows, cols=cols, alive=frozenset(cells))

    @classmethod
    def random(
        cls,
        rows: int,
        cols: int,
        density: float = 0.22,
        rng: Random | None = None,
    ) -> "Board":
        """Genera un tablero aleatorio con la densidad indicada (0 a 1)."""
        if not 0 <= density <= 1:
            raise ValueError("La densidad debe estar entre 0 y 1.")

        randomizer = rng or Random()
        cells = {
            (row, col)
            for row in range(rows)
            for col in range(cols)
            if randomizer.random() < density
        }
        return cls(rows=rows, cols=cols, alive=frozenset(cells))

    @property
    def population(self) -> int:
        """Cantidad de células vivas."""
        return len(self.alive)

    @property
    def is_empty(self) -> bool:
        return not self.alive

    def to_grid(self) -> Grid:
        """Convierte el tablero en una matriz de enteros lista para JSON."""
        grid = [[0] * self.cols for _ in range(self.rows)]
        for row, col in self.alive:
            grid[row][col] = 1
        return grid

    def toggle(self, row: int, col: int) -> "Board":
        """Devuelve un tablero con la célula indicada invertida."""
        if not (0 <= row < self.rows and 0 <= col < self.cols):
            raise IndexError("La célula está fuera del tablero.")

        cells = set(self.alive)
        if (row, col) in cells:
            cells.remove((row, col))
        else:
            cells.add((row, col))
        return Board(self.rows, self.cols, frozenset(cells))

    def stamp(
        self,
        cells: Iterable[Cell],
        top: int,
        left: int,
    ) -> "Board":
        """Dibuja un patrón sobre el tablero sin borrar lo que ya existe.

        Las células fuera de los límites se omiten, por lo que estampar un
        patrón grande en un tablero pequeño nunca lanza una excepción.
        """
        stamped = set(self.alive)
        for row, col in cells:
            target_row = top + row
            target_col = left + col
            if 0 <= target_row < self.rows and 0 <= target_col < self.cols:
                stamped.add((target_row, target_col))
        return Board(self.rows, self.cols, frozenset(stamped))

    def step(self, wrap: bool = False) -> "Board":
        """Calcula la siguiente generación con las reglas B3/S23.

        Con ``wrap=True`` los bordes se conectan formando un toroide.
        """
        neighbor_counts: dict[Cell, int] = {}

        for row, col in self.alive:
            for dr, dc in _NEIGHBOR_OFFSETS:
                if wrap:
                    neighbor = (
                        (row + dr) % self.rows,
                        (col + dc) % self.cols,
                    )
                else:
                    neighbor = (row + dr, col + dc)
                    if not (
                        0 <= neighbor[0] < self.rows
                        and 0 <= neighbor[1] < self.cols
                    ):
                        continue

                neighbor_counts[neighbor] = neighbor_counts.get(neighbor, 0) + 1

        next_alive = {
            cell
            for cell, count in neighbor_counts.items()
            if count == 3 or (count == 2 and cell in self.alive)
        }
        return Board(self.rows, self.cols, frozenset(next_alive))
