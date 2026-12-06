"""Puente entre Streamlit y el tablero interactivo en canvas."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

from streamlit.components.v1 import declare_component

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"

_life_grid = declare_component("life_grid", path=str(FRONTEND_DIR))


def life_grid(
    *,
    grid: list[list[int]],
    palette: dict[str, str],
    cell_style: str,
    speed: int,
    running: bool,
    generation: int,
    key: str,
    on_change: Callable[[], None] | None = None,
) -> Any:
    """Renderiza el tablero editable y devuelve el último evento del cliente.

    El componente envía dos tipos de eventos a Python:

    - ``edit``: incluye la matriz completa tras dibujar con el ratón.
    - ``tick``: una señal de reloj para que Python calcule la generación
      siguiente. JavaScript nunca aplica las reglas del Juego de la Vida.
    """
    return _life_grid(
        grid=grid,
        palette=palette,
        cellStyle=cell_style,
        speed=speed,
        running=running,
        generation=generation,
        key=key,
        on_change=on_change,
        default=None,
    )
