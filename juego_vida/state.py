"""Estado de la sesión y acciones del juego.

Streamlit vuelve a ejecutar el script en cada interacción. Este módulo concentra
el estado persistente y las acciones para que ``app.py`` se limite a componer la
interfaz.
"""

from __future__ import annotations

from typing import Any

import streamlit as st

from .board import Board
from .patterns import PATTERNS, board_with_pattern, demo_board
from .themes import (
    CELL_STYLES,
    DEFAULT_CELL_STYLE,
    DEFAULT_PALETTE,
    PALETTES,
)

ROWS = 40
COLS = 40

BOARD = "life_board"
GENERATION = "life_generation"
RUNNING = "life_running"
LAST_NONCE = "life_last_nonce"
NOTICE = "life_notice"
PATTERN = "life_pattern"
PALETTE = "life_palette"
CELL_STYLE = "life_cell_style"
SPEED = "life_speed"
GRID = "life_grid"

DEFAULT_SPEED = 8
DEFAULT_PATTERN = "glider"
RANDOM_DENSITY = 0.24


def init_state() -> None:
    """Inicializa el estado una sola vez por sesión de navegador."""
    defaults: dict[str, Any] = {
        BOARD: demo_board(ROWS, COLS),
        GENERATION: 0,
        RUNNING: False,
        LAST_NONCE: None,
        NOTICE: None,
        PATTERN: DEFAULT_PATTERN,
        PALETTE: DEFAULT_PALETTE,
        CELL_STYLE: DEFAULT_CELL_STYLE,
        SPEED: DEFAULT_SPEED,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    # Defensa ante valores de sesión inválidos (por ejemplo, tras recargar una
    # sección o al modificar el estado desde las herramientas de desarrollo).
    if st.session_state[PATTERN] not in PATTERNS:
        st.session_state[PATTERN] = DEFAULT_PATTERN
    if st.session_state[PALETTE] not in PALETTES:
        st.session_state[PALETTE] = DEFAULT_PALETTE
    if st.session_state[CELL_STYLE] not in CELL_STYLES:
        st.session_state[CELL_STYLE] = DEFAULT_CELL_STYLE


def current_board() -> Board:
    return st.session_state[BOARD]


def queue_notice(message: str, icon: str = "✨") -> None:
    """Programa un aviso que se mostrará en la próxima ejecución del panel."""
    st.session_state[NOTICE] = {"message": message, "icon": icon}


def show_pending_notice() -> None:
    notice = st.session_state.get(NOTICE)
    if notice:
        st.session_state[NOTICE] = None
        st.toast(notice["message"], icon=notice.get("icon", "✨"))


# ---------------------------------------------------------------------------
# Acciones de los botones
# ---------------------------------------------------------------------------


def start_simulation() -> None:
    if not current_board().is_empty:
        st.session_state[RUNNING] = True


def pause_simulation() -> None:
    st.session_state[RUNNING] = False


def step_simulation() -> None:
    if not st.session_state[RUNNING]:
        _advance_generations(1)


def clear_simulation() -> None:
    board = current_board()
    st.session_state[BOARD] = Board.empty(board.rows, board.cols)
    st.session_state[GENERATION] = 0
    st.session_state[RUNNING] = False
    queue_notice("Tablero limpio. Dibuja tu primer universo.", "🧹")


def randomize_simulation() -> None:
    board = current_board()
    st.session_state[BOARD] = Board.random(
        board.rows,
        board.cols,
        density=RANDOM_DENSITY,
    )
    st.session_state[GENERATION] = 0
    st.session_state[RUNNING] = False
    queue_notice("Nuevo universo aleatorio generado.", "🎲")


def load_selected_pattern() -> None:
    pattern = PATTERNS.get(st.session_state.get(PATTERN, DEFAULT_PATTERN))
    if pattern is None:
        return

    board = current_board()
    st.session_state[BOARD] = board_with_pattern(
        board.rows,
        board.cols,
        pattern,
    )
    st.session_state[GENERATION] = 0
    st.session_state[RUNNING] = False
    queue_notice(f"«{pattern.name}» cargado en el centro del tablero.", "✨")


# ---------------------------------------------------------------------------
# Avance de generaciones y eventos del canvas
# ---------------------------------------------------------------------------


def _advance_generations(count: int) -> None:
    """Avanza ``count`` generaciones y se detiene ante un estado terminal.

    El canvas puede agrupar varias generaciones en un solo tick cuando la
    velocidad elegida supera la latencia de ida y vuelta con Streamlit.
    """
    for _ in range(max(1, min(30, count))):
        board = current_board()
        following = board.step(wrap=False)

        st.session_state[BOARD] = following
        st.session_state[GENERATION] += 1

        if following.is_empty:
            st.session_state[RUNNING] = False
            queue_notice(
                "El universo se apagó: ya no quedan células vivas.",
                "🌑",
            )
            return

        if following == board:
            st.session_state[RUNNING] = False
            queue_notice(
                "El universo alcanzó un estado estable y dejó de evolucionar.",
                "🌿",
            )
            return


def handle_grid_event() -> None:
    """Procesa el valor emitido por el componente del tablero.

    Se registra como ``on_change`` del componente personalizado. Streamlit lo
    ejecuta antes de repintar, por lo que el resto del panel ya ve el estado
    actualizado.
    """
    payload = st.session_state.get(GRID)
    if not isinstance(payload, dict):
        return

    nonce = payload.get("nonce")
    if not nonce or nonce == st.session_state.get(LAST_NONCE):
        return
    st.session_state[LAST_NONCE] = nonce

    action = payload.get("action")

    if action == "tick":
        if st.session_state[RUNNING]:
            try:
                steps = int(payload.get("steps", 1))
            except (TypeError, ValueError):
                steps = 1
            _advance_generations(steps)
        return

    if action != "edit":
        return

    raw_grid = payload.get("grid")
    board = current_board()
    try:
        incoming = Board.from_grid(raw_grid)
    except (TypeError, ValueError):
        return

    if incoming.rows != board.rows or incoming.cols != board.cols:
        return

    st.session_state[BOARD] = incoming
    if incoming.is_empty and st.session_state[RUNNING]:
        st.session_state[RUNNING] = False
        queue_notice("No quedan células vivas; simulación pausada.", "⏸️")
