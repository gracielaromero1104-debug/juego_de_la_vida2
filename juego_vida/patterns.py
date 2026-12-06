"""Catálogo de patrones clásicos del Juego de la Vida.

Los patrones se escriben como arte ASCII (``O`` = célula viva) para que sean
fáciles de leer y de ampliar. Al analizarlos se recorta el margen sobrante y se
calcula su caja mínima.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from .board import Board, Cell

CATEGORY_ORDER = (
    "Osciladores",
    "Naves",
    "Estáticas",
    "Semillas",
    "Cañones",
)


@dataclass(frozen=True, slots=True)
class Pattern:
    """Una figura clásica normalizada al origen ``(0, 0)``."""

    key: str
    name: str
    category: str
    description: str
    cells: tuple[Cell, ...]
    width: int
    height: int

    @property
    def population(self) -> int:
        return len(self.cells)


def _pattern(
    key: str,
    name: str,
    category: str,
    description: str,
    art: str,
) -> Pattern:
    """Convierte un diagrama ASCII en un :class:`Pattern` recortado."""
    lines = [line for line in art.strip("\n").splitlines() if line.strip()]
    if not lines:
        raise ValueError(f"El patrón {key!r} está vacío.")

    raw_cells = [
        (row, col)
        for row, line in enumerate(lines)
        for col, char in enumerate(line)
        if char.upper() == "O"
    ]
    if not raw_cells:
        raise ValueError(f"El patrón {key!r} no contiene células vivas.")

    min_row = min(row for row, _ in raw_cells)
    min_col = min(col for _, col in raw_cells)
    cells = tuple(sorted((row - min_row, col - min_col) for row, col in raw_cells))
    height = max(row for row, _ in cells) + 1
    width = max(col for _, col in cells) + 1

    return Pattern(
        key=key,
        name=name,
        category=category,
        description=description,
        cells=cells,
        width=width,
        height=height,
    )


PATTERNS: dict[str, Pattern] = {
    pattern.key: pattern
    for pattern in (
        # Osciladores -------------------------------------------------------
        _pattern(
            "blinker",
            "Parpadeo",
            "Osciladores",
            "El oscilador más elemental: tres células que respiran con periodo 2.",
            """
            .O.
            .O.
            .O.
            """,
        ),
        _pattern(
            "toad",
            "Sapo",
            "Osciladores",
            "Dos filas que intercambian su forma cada dos generaciones.",
            """
            .OOO
            OOO.
            """,
        ),
        _pattern(
            "beacon",
            "Faro",
            "Osciladores",
            "Dos bloques que se encienden y apagan con un pulso de periodo 2.",
            """
            OO..
            OO..
            ..OO
            ..OO
            """,
        ),
        _pattern(
            "pulsar",
            "Púlsar",
            "Osciladores",
            "Un oscilador de periodo 3, simétrico y elegante, con 48 células.",
            """
            ..OOO...OOO..
            .............
            O....O.O....O
            O....O.O....O
            O....O.O....O
            ..OOO...OOO..
            .............
            ..OOO...OOO..
            O....O.O....O
            O....O.O....O
            O....O.O....O
            .............
            ..OOO...OOO..
            """,
        ),
        _pattern(
            "pentadecathlon",
            "Pentadecátlon",
            "Osciladores",
            "Un oscilador de periodo 15: un latido largo y fascinante.",
            """
            ..O....O..
            OO.OOOO.OO
            ..O....O..
            """,
        ),
        # Naves -------------------------------------------------------------
        _pattern(
            "glider",
            "Planeador",
            "Naves",
            "La nave más famosa: avanza en diagonal una célula cada 4 generaciones.",
            """
            .O.
            ..O
            OOO
            """,
        ),
        _pattern(
            "lwss",
            "Nave ligera (LWSS)",
            "Naves",
            "Una nave horizontal que se desplaza dos columnas cada 4 generaciones.",
            """
            .OOOO
            O...O
            ....O
            O..O.
            """,
        ),
        # Estructuras estables ---------------------------------------------
        _pattern(
            "block",
            "Bloque",
            "Estáticas",
            "Cuatro células en un cuadrado perfecto. Nunca cambia.",
            """
            OO
            OO
            """,
        ),
        _pattern(
            "beehive",
            "Colmena",
            "Estáticas",
            "Una estructura estable con forma de panal de seis células.",
            """
            .OO.
            O..O
            .OO.
            """,
        ),
        _pattern(
            "loaf",
            "Pan",
            "Estáticas",
            "Siete células que se mantienen unidas generación tras generación.",
            """
            .OO.
            O..O
            .O.O
            ..O.
            """,
        ),
        _pattern(
            "boat",
            "Bote",
            "Estáticas",
            "Una pequeña forma estable con un extremo puntiagudo.",
            """
            OO.
            O.O
            .O.
            """,
        ),
        _pattern(
            "tub",
            "Tina",
            "Estáticas",
            "Un anillo de cuatro células alrededor de un hueco.",
            """
            .O.
            O.O
            .O.
            """,
        ),
        # Semillas y patrones de larga vida ---------------------------------
        _pattern(
            "r-pentomino",
            "R-pentomino",
            "Semillas",
            "Solo cinco células que generan caos durante más de 1 100 generaciones.",
            """
            .OO
            OO.
            .O.
            """,
        ),
        _pattern(
            "acorn",
            "Bellota",
            "Semillas",
            "Siete células que tardan miles de generaciones en estabilizarse.",
            """
            .O.....
            ...O...
            OO..OOO
            """,
        ),
        _pattern(
            "diehard",
            "Duro de matar",
            "Semillas",
            "Desaparece después de 130 generaciones dejando solo seis bloques.",
            """
            ......O.
            OO......
            .O...OOO
            """,
        ),
        # Cañones -----------------------------------------------------------
        _pattern(
            "gosper-gun",
            "Cañón de Gosper",
            "Cañones",
            "Lanza un planeador cada 30 generaciones. Una obra maestra de 1970.",
            """
            ........................O...........
            ......................O.O...........
            ............OO......OO............OO
            ...........O...O....OO............OO
            OO........O.....O...OO..............
            OO........O...O.OO....O.O...........
            ..........O.....O.......O...........
            ...........O...O....................
            ............OO......................
            """,
        ),
    )
}


def ordered_patterns() -> tuple[Pattern, ...]:
    """Devuelve todas las figuras agrupadas por categoría."""
    category_index = {name: index for index, name in enumerate(CATEGORY_ORDER)}
    return tuple(
        sorted(
            PATTERNS.values(),
            key=lambda item: (category_index[item.category], item.name.lower()),
        )
    )


def centered_top_left(
    board: Board,
    pattern: Pattern,
) -> tuple[int, int]:
    """Calcula la posición para centrar una figura en el tablero."""
    top = max(0, (board.rows - pattern.height) // 2)
    left = max(0, (board.cols - pattern.width) // 2)
    return top, left


def board_with_pattern(
    rows: int,
    cols: int,
    pattern: Pattern,
) -> Board:
    """Crea un tablero vacío con la figura centrada."""
    board = Board.empty(rows, cols)
    top, left = centered_top_left(board, pattern)
    return board.stamp(pattern.cells, top, left)


def demo_board(rows: int, cols: int) -> Board:
    """Pinta una escena inicial reconocible: un púlsar y dos planeadores."""
    board = board_with_pattern(rows, cols, PATTERNS["pulsar"])

    placements: Iterable[tuple[str, int, int]] = (
        ("glider", 4, 4),
        ("glider", 4, max(0, cols - 9)),
    )
    for key, top, left in placements:
        board = board.stamp(PATTERNS[key].cells, top, left)

    return board
