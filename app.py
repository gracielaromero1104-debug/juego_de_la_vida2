"""Aplicación Streamlit del Juego de la Vida.

Ejecuta con:
    streamlit run app.py
"""

from __future__ import annotations

import streamlit as st

from juego_vida import state
from juego_vida import ui
from juego_vida.component import life_grid
from juego_vida.patterns import PATTERNS, ordered_patterns
from juego_vida.themes import (
    CELL_STYLES,
    PALETTES,
    component_palette,
    get_palette,
)

st.set_page_config(
    page_title="Juego de la Vida · Conway",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

state.init_state()
palette = get_palette(st.session_state[state.PALETTE])
ui.inject_css(palette)
ui.render_hero()


def render_pattern_card() -> None:
    patterns = ordered_patterns()
    options = [pattern.key for pattern in patterns]

    with st.container(border=True, key="card-patterns"):
        ui.section_header(
            "patterns",
            "Patrones clásicos",
            "Elige una figura y colócala en el centro.",
        )
        st.selectbox(
            "Figura",
            options=options,
            format_func=lambda key: (
                f"{PATTERNS[key].category} · {PATTERNS[key].name}"
            ),
            key=state.PATTERN,
            placeholder="Elige una figura",
        )

        selected_pattern = PATTERNS[st.session_state[state.PATTERN]]
        st.markdown(
            ui.pattern_preview_html(selected_pattern),
            unsafe_allow_html=True,
        )
        st.button(
            "Cargar figura",
            key="load-pattern",
            icon=":material/add_box:",
            type="primary",
            width="stretch",
            on_click=state.load_selected_pattern,
        )


def render_speed_card() -> None:
    with st.container(border=True, key="card-speed"):
        ui.section_header(
            "speed",
            "Ritmo",
            "Define cuántas generaciones avanzan por segundo.",
        )
        st.slider(
            "Velocidad",
            1,
            20,
            key=state.SPEED,
        )
        st.markdown(
            '<div class="range-labels"><span>Lento</span><span>Rápido</span></div>',
            unsafe_allow_html=True,
        )


def render_appearance_card() -> None:
    with st.container(border=True, key="card-appearance"):
        ui.section_header(
            "appearance",
            "Atmósfera",
            "Cambia la luz y la forma de las células.",
        )
        st.selectbox(
            "Paleta",
            options=list(PALETTES),
            format_func=lambda key: PALETTES[key].label,
            key=state.PALETTE,
            placeholder="Elige una paleta",
        )
        st.markdown(
            f'<p class="field-note">{palette.description}</p>',
            unsafe_allow_html=True,
        )
        st.segmented_control(
            "Forma de las células",
            options=list(CELL_STYLES),
            format_func=lambda key: CELL_STYLES[key],
            key=state.CELL_STYLE,
            width="stretch",
        )


def render_settings() -> None:
    render_pattern_card()
    render_speed_card()
    render_appearance_card()


@st.fragment
def render_game() -> None:
    """Panel interactivo aislado para que dibujar no recargue toda la página."""
    state.show_pending_notice()

    board = state.current_board()
    running = bool(st.session_state[state.RUNNING])
    speed = int(st.session_state[state.SPEED])
    generation = int(st.session_state[state.GENERATION])

    st.markdown(
        ui.hud_html(
            generation=generation,
            population=board.population,
            speed=speed,
            running=running,
        ),
        unsafe_allow_html=True,
    )

    with st.container(key="game-actions"):
        start_col, pause_col, step_col, clear_col, random_col = st.columns(
            (1.02, 1.02, 0.9, 0.96, 1.1),
            gap="small",
        )

        with start_col:
            st.button(
                "Iniciar",
                key="start-simulation",
                icon=":material/play_arrow:",
                type="secondary" if running else "primary",
                width="stretch",
                disabled=running or board.is_empty,
                on_click=state.start_simulation,
            )
        with pause_col:
            st.button(
                "Pausar",
                key="pause-simulation",
                icon=":material/pause:",
                type="primary" if running else "secondary",
                width="stretch",
                disabled=not running,
                on_click=state.pause_simulation,
            )
        with step_col:
            st.button(
                "Paso",
                key="step-simulation",
                icon=":material/skip_next:",
                width="stretch",
                disabled=running or board.is_empty,
                on_click=state.step_simulation,
            )
        with clear_col:
            st.button(
                "Limpiar",
                key="clear-board",
                icon=":material/delete:",
                width="stretch",
                disabled=board.is_empty and generation == 0,
                on_click=state.clear_simulation,
            )
        with random_col:
            st.button(
                "Aleatorio",
                key="random-board",
                icon=":material/casino:",
                width="stretch",
                on_click=state.randomize_simulation,
            )

    life_grid(
        grid=board.to_grid(),
        palette=component_palette(palette),
        cell_style=st.session_state[state.CELL_STYLE],
        speed=speed,
        running=running,
        generation=generation,
        key=state.GRID,
        on_change=state.handle_grid_event,
    )

    st.markdown(ui.board_hint_html(board.rows, board.cols), unsafe_allow_html=True)


with st.container(key="main-layout"):
    left_column, right_column = st.columns((1.55, 1), gap="large")

    # La columna de controles se ejecuta primero para que el panel del juego
    # reciba inmediatamente cambios de patrón, tema o velocidad.
    with right_column:
        render_settings()

    with left_column:
        with st.container(key="game-shell"):
            render_game()

st.markdown(
    """
    <footer class="app-footer">
      <span>Conway · 1970</span>
      <span class="footer-separator"></span>
      <span>Python + Streamlit</span>
    </footer>
    """,
    unsafe_allow_html=True,
)
