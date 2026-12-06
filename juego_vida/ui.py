"""Componentes visuales y estilos de la interfaz Streamlit."""

from __future__ import annotations

import streamlit as st

from .patterns import Pattern
from .themes import Palette


_ICONS = {
    "patterns": """
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
             stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"
             aria-hidden="true">
          <rect x="3" y="3" width="7" height="7" rx="1.7"/>
          <rect x="14" y="3" width="7" height="7" rx="1.7"/>
          <rect x="3" y="14" width="7" height="7" rx="1.7"/>
          <rect x="14" y="14" width="7" height="7" rx="1.7"/>
        </svg>
    """,
    "speed": """
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
             stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"
             aria-hidden="true">
          <circle cx="12" cy="13" r="8"/>
          <path d="M12 13l3.2-4.2"/>
          <path d="M9 2.5h6"/>
          <path d="M12 2.5v2"/>
        </svg>
    """,
    "appearance": """
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
             stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"
             aria-hidden="true">
          <path d="M12 3a9 9 0 1 0 0 18c1.8 0 2.2-1.2 1.3-2.2-1-1.1-.2-2.6 1.2-2.6H17a4 4 0 0 0 4-4C21 7.2 17 3 12 3Z"/>
          <circle cx="7.5" cy="11" r="1"/>
          <circle cx="10" cy="7.2" r="1"/>
          <circle cx="15" cy="7.4" r="1"/>
          <circle cx="18" cy="11" r="1"/>
        </svg>
    """,
}


def inject_css(palette: Palette) -> None:
    """Aplica la identidad visual y adapta los widgets nativos de Streamlit."""
    variables = f"""
    <style>
    @import url("https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap");

    :root {{
      --page-from: {palette.page_from};
      --page-to: {palette.page_to};
      --surface: {palette.panel};
      --surface-raised: {palette.panel_raised};
      --border: {palette.border};
      --text: {palette.text};
      --muted: {palette.muted};
      --accent: {palette.accent};
      --accent-ink: {palette.accent_ink};
      --cell-birth: {palette.cell_birth};
      --cell-mature: {palette.cell_mature};
    }}
    </style>
    """
    st.markdown(variables + _BASE_CSS, unsafe_allow_html=True)


def render_hero() -> None:
    st.markdown(
        """
        <header class="hero">
          <div class="hero-copy">
            <div class="eyebrow">
              <span class="eyebrow-dot"></span>
              Autómata celular · Regla B3/S23
            </div>
            <h1 class="hero-title">Juego de la <em>vida</em></h1>
            <p class="hero-sub">
              Dibuja un universo diminuto y observa cómo unas pocas reglas
              hacen emerger movimiento, orden y caos.
            </p>
          </div>
          <aside class="rule-card" aria-label="Reglas de Conway">
            <div class="rule-card-label">Las reglas de Conway</div>
            <div class="rule-line">
              <span class="rule-number">3</span>
              <span>vecinos <b>→</b> nace</span>
            </div>
            <div class="rule-line">
              <span class="rule-number">2·3</span>
              <span>vecinos <b>→</b> sobrevive</span>
            </div>
          </aside>
        </header>
        """,
        unsafe_allow_html=True,
    )


def section_header(icon: str, title: str, subtitle: str) -> None:
    st.markdown(
        f"""
        <div class="card-heading">
          <span class="icon-chip">{_ICONS[icon]}</span>
          <div>
            <h3>{title}</h3>
            <p>{subtitle}</p>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def hud_html(
    *,
    generation: int,
    population: int,
    speed: int,
    running: bool,
) -> str:
    status_label = "Evolucionando" if running else "En pausa"
    status_class = "is-live" if running else ""
    formatted_generation = f"{generation:,}".replace(",", " ")
    formatted_population = f"{population:,}".replace(",", " ")

    return f"""
    <div class="hud">
      <div class="hud-stat">
        <span class="hud-label">Generación</span>
        <strong class="hud-value">{formatted_generation}</strong>
      </div>
      <div class="hud-stat">
        <span class="hud-label">Células vivas</span>
        <strong class="hud-value">{formatted_population}</strong>
      </div>
      <div class="hud-stat hud-stat--compact">
        <span class="hud-label">Ritmo</span>
        <strong class="hud-value">{speed}<span class="hud-unit"> gen/s</span></strong>
      </div>
      <div class="status-chip {status_class}">
        <span class="status-dot"></span>
        {status_label}
      </div>
    </div>
    """


def pattern_preview_html(pattern: Pattern) -> str:
    """Crea una miniatura estática del patrón seleccionado."""
    max_side = max(pattern.width, pattern.height)
    cell_size = max(3, min(16, 112 // max_side))
    alive = set(pattern.cells)
    cells_html = "".join(
        '<span class="p-cell on"></span>' if (row, col) in alive
        else '<span class="p-cell"></span>'
        for row in range(pattern.height)
        for col in range(pattern.width)
    )

    return f"""
    <div class="pattern-preview-card">
      <div class="pattern-preview" aria-hidden="true">
        <div class="pattern-grid" style="
          grid-template-columns: repeat({pattern.width}, {cell_size}px);
          grid-auto-rows: {cell_size}px;
        ">{cells_html}</div>
      </div>
      <div class="pattern-info">
        <span class="pattern-category">{pattern.category}</span>
        <p>{pattern.description}</p>
        <span class="pattern-meta">{pattern.width} × {pattern.height} · {pattern.population} células</span>
      </div>
    </div>
    """


def board_hint_html(rows: int, cols: int) -> str:
    return f"""
    <div class="board-hint">
      <span class="board-hint-item">
        <span class="hint-icon">+</span>
        Haz clic o arrastra para dibujar
      </span>
      <span class="board-hint-engine">Motor Python · {rows} × {cols}</span>
    </div>
    """


_BASE_CSS = r"""
<style>
  html, body {
    font-family: "Manrope", "Segoe UI", system-ui, -apple-system, sans-serif;
  }

  .stApp,
  .stApp p,
  .stApp label,
  .stApp input,
  .stApp textarea,
  .stApp select,
  .stApp button,
  .stApp [data-testid="stMarkdownContainer"] {
    font-family: "Manrope", "Segoe UI", system-ui, -apple-system, sans-serif;
  }

  [data-testid="stIconMaterial"] {
    font-family: "Material Symbols Rounded", "Material Symbols Outlined", sans-serif !important;
    font-weight: normal !important;
    font-style: normal !important;
    font-size: 1.05rem !important;
    line-height: 1 !important;
    letter-spacing: normal !important;
    text-transform: none !important;
    white-space: nowrap !important;
    font-feature-settings: "liga" !important;
    -webkit-font-feature-settings: "liga" !important;
  }

  .stApp {
    color: var(--text);
    background:
      radial-gradient(1000px 620px at 12% -10%,
        color-mix(in srgb, var(--accent) 12%, transparent), transparent 64%),
      radial-gradient(850px 520px at 105% 4%,
        color-mix(in srgb, var(--accent) 6%, transparent), transparent 62%),
      linear-gradient(168deg, var(--page-from) 0%, var(--page-to) 82%);
    background-attachment: fixed;
  }

  [data-testid="stAppViewContainer"],
  [data-testid="stMain"] {
    background: transparent;
  }

  [data-testid="stHeader"] {
    background: transparent;
    height: 2.3rem;
  }

  [data-testid="stToolbar"] {
    right: 1rem;
    top: 0.35rem;
  }

  #MainMenu, footer, [data-testid="stDecoration"],
  [data-testid="stStatusWidget"], .stAppDeployButton {
    display: none !important;
    visibility: hidden !important;
  }

  .block-container {
    max-width: 1320px;
    padding: clamp(1.15rem, 2.6vw, 2.4rem) clamp(1rem, 3vw, 2.6rem) 3rem;
  }

  ::selection {
    background: color-mix(in srgb, var(--accent) 36%, transparent);
    color: var(--text);
  }

  /* ---------------------------------------------------------------
   * Cabecera editorial
   * --------------------------------------------------------------- */

  .hero {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: clamp(1.4rem, 4vw, 4rem);
    padding: 1.1rem 0 clamp(1.7rem, 3vw, 2.6rem);
  }

  .hero-copy { max-width: 760px; }

  .eyebrow {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    color: var(--muted);
    font-size: 0.7rem;
    font-weight: 800;
    letter-spacing: 0.18em;
    text-transform: uppercase;
  }

  .eyebrow-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--accent);
    box-shadow: 0 0 0 4px color-mix(in srgb, var(--accent) 10%, transparent),
                0 0 15px var(--accent);
    animation: breathe 2.8s ease-in-out infinite;
  }

  .hero-title {
    margin: 0.55rem 0 0.7rem;
    color: var(--text);
    font-family: "Space Grotesk", "Segoe UI", sans-serif;
    font-size: clamp(2.9rem, 6.4vw, 5.2rem);
    font-weight: 700;
    line-height: 0.93;
    letter-spacing: -0.065em;
  }

  .hero-title em {
    color: var(--accent);
    font-style: normal;
    text-shadow: 0 0 38px color-mix(in srgb, var(--accent) 32%, transparent);
  }

  .hero-sub {
    max-width: 580px;
    margin: 0;
    color: var(--muted);
    font-size: clamp(0.92rem, 1.3vw, 1.04rem);
    line-height: 1.7;
  }

  .rule-card {
    flex: 0 0 auto;
    width: min(260px, 32vw);
    padding: 1.1rem 1.2rem;
    border: 1px solid var(--border);
    border-radius: 19px;
    background:
      linear-gradient(145deg,
        color-mix(in srgb, var(--surface-raised) 82%, transparent),
        color-mix(in srgb, var(--surface) 70%, transparent));
    box-shadow: 0 24px 55px -42px #000;
    backdrop-filter: blur(12px);
  }

  .rule-card-label {
    margin-bottom: 0.8rem;
    color: var(--muted);
    font-size: 0.62rem;
    font-weight: 800;
    letter-spacing: 0.16em;
    text-transform: uppercase;
  }

  .rule-line {
    display: flex;
    align-items: center;
    gap: 0.65rem;
    padding: 0.38rem 0;
    color: var(--muted);
    font-size: 0.78rem;
    font-weight: 600;
  }

  .rule-line + .rule-line {
    border-top: 1px solid color-mix(in srgb, var(--border) 70%, transparent);
  }

  .rule-line b { color: var(--accent); font-weight: 800; }

  .rule-number {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    min-width: 2.2rem;
    height: 1.65rem;
    padding: 0 0.4rem;
    border: 1px solid color-mix(in srgb, var(--accent) 24%, var(--border));
    border-radius: 7px;
    background: color-mix(in srgb, var(--accent) 8%, transparent);
    color: var(--accent);
    font-family: "Space Grotesk", monospace;
    font-size: 0.73rem;
    font-weight: 700;
  }

  @keyframes breathe {
    0%, 100% { opacity: 0.6; transform: scale(0.9); }
    50% { opacity: 1; transform: scale(1.08); }
  }

  /* ---------------------------------------------------------------
   * Contenedores y tarjetas
   * --------------------------------------------------------------- */

  .st-key-game-shell {
    padding: clamp(0.8rem, 1.5vw, 1.2rem) !important;
    border: 1px solid color-mix(in srgb, var(--border) 88%, transparent) !important;
    border-radius: 27px !important;
    background:
      radial-gradient(650px 370px at 20% 0%,
        color-mix(in srgb, var(--accent) 5%, transparent), transparent 70%),
      linear-gradient(155deg,
        color-mix(in srgb, var(--surface) 92%, rgba(255,255,255,0.03)),
        var(--page-to)) !important;
    box-shadow:
      0 34px 90px -58px #000,
      inset 0 1px 0 rgba(255, 255, 255, 0.035) !important;
  }

  [data-testid="stVerticalBlockBorderWrapper"] {
    border: 1px solid color-mix(in srgb, var(--border) 90%, transparent) !important;
    border-radius: 22px !important;
    background:
      linear-gradient(145deg,
        color-mix(in srgb, var(--surface-raised) 74%, transparent),
        color-mix(in srgb, var(--surface) 72%, transparent)) !important;
    box-shadow:
      0 24px 62px -48px #000,
      inset 0 1px 0 rgba(255, 255, 255, 0.026) !important;
    overflow: hidden;
  }

  [data-testid="stVerticalBlockBorderWrapper"] > div {
    padding: 0.85rem 0.95rem 0.9rem !important;
  }

  [data-testid="stVerticalBlockBorderWrapper"] [data-testid="stVerticalBlock"] {
    gap: 0.65rem;
  }

  .st-key-card-patterns,
  .st-key-card-speed,
  .st-key-card-appearance {
    padding: 1rem 1.05rem 1.05rem !important;
    border: 1px solid color-mix(in srgb, var(--border) 90%, transparent) !important;
    border-radius: 21px !important;
    background:
      linear-gradient(145deg,
        color-mix(in srgb, var(--surface-raised) 70%, transparent),
        color-mix(in srgb, var(--surface) 76%, transparent)) !important;
    box-shadow:
      0 26px 64px -50px #000,
      inset 0 1px 0 rgba(255, 255, 255, 0.028) !important;
  }

  .card-heading {
    display: flex;
    align-items: flex-start;
    gap: 0.75rem;
    margin-bottom: 0.2rem;
  }

  .icon-chip {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex: 0 0 auto;
    width: 35px;
    height: 35px;
    margin-top: 0.1rem;
    border: 1px solid color-mix(in srgb, var(--accent) 18%, var(--border));
    border-radius: 11px;
    background: color-mix(in srgb, var(--accent) 7%, transparent);
    color: var(--accent);
  }

  .icon-chip svg { width: 18px; height: 18px; }

  .card-heading h3 {
    margin: 0;
    color: var(--text);
    font-family: "Space Grotesk", "Segoe UI", sans-serif;
    font-size: 1.02rem;
    font-weight: 600;
    letter-spacing: -0.02em;
  }

  .card-heading p {
    margin: 0.18rem 0 0;
    color: var(--muted);
    font-size: 0.73rem;
    line-height: 1.45;
  }

  /* ---------------------------------------------------------------
   * Panel del juego
   * --------------------------------------------------------------- */

  .hud {
    display: flex;
    align-items: stretch;
    gap: 0.48rem;
    flex-wrap: wrap;
    margin: 0.1rem 0 0.72rem;
  }

  .hud-stat {
    flex: 1 1 92px;
    min-width: 88px;
    padding: 0.58rem 0.75rem 0.54rem;
    border: 1px solid color-mix(in srgb, var(--border) 76%, transparent);
    border-radius: 13px;
    background: color-mix(in srgb, var(--surface-raised) 48%, transparent);
  }

  .hud-label {
    display: block;
    margin-bottom: 0.14rem;
    color: var(--muted);
    font-size: 0.56rem;
    font-weight: 800;
    letter-spacing: 0.13em;
    line-height: 1.3;
    text-transform: uppercase;
  }

  .hud-value {
    display: block;
    color: var(--text);
    font-family: "Space Grotesk", "Segoe UI", sans-serif;
    font-size: 1.24rem;
    font-weight: 600;
    line-height: 1.1;
    letter-spacing: -0.035em;
    font-variant-numeric: tabular-nums;
  }

  .hud-unit {
    color: var(--muted);
    font-family: "Manrope", sans-serif;
    font-size: 0.63rem;
    font-weight: 600;
    letter-spacing: 0;
  }

  .status-chip {
    display: inline-flex;
    align-items: center;
    align-self: stretch;
    gap: 0.42rem;
    margin-left: auto;
    padding: 0 0.8rem;
    border: 1px solid color-mix(in srgb, var(--border) 76%, transparent);
    border-radius: 13px;
    background: color-mix(in srgb, var(--surface-raised) 44%, transparent);
    color: var(--muted);
    font-size: 0.7rem;
    font-weight: 700;
    white-space: nowrap;
  }

  .status-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: var(--muted);
  }

  .status-chip.is-live {
    border-color: color-mix(in srgb, var(--accent) 32%, var(--border));
    background: color-mix(in srgb, var(--accent) 9%, transparent);
    color: var(--accent);
  }

  .status-chip.is-live .status-dot {
    background: var(--accent);
    box-shadow: 0 0 10px var(--accent);
    animation: breathe 1.8s ease-in-out infinite;
  }

  .st-key-game-actions {
    gap: 0 !important;
  }

  .st-key-game-actions [data-testid="stHorizontalBlock"] {
    gap: 0.48rem !important;
  }

  .board-hint {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    margin-top: 0.72rem;
    padding: 0 0.16rem;
    color: var(--muted);
    font-size: 0.69rem;
    font-weight: 600;
  }

  .board-hint-item {
    display: inline-flex;
    align-items: center;
    gap: 0.42rem;
  }

  .hint-icon {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 17px;
    height: 17px;
    border: 1px solid var(--border);
    border-radius: 5px;
    color: var(--accent);
    font-size: 0.72rem;
    font-weight: 700;
  }

  .board-hint-engine {
    color: color-mix(in srgb, var(--muted) 72%, transparent);
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.07em;
    text-transform: uppercase;
  }

  /* ---------------------------------------------------------------
   * Miniatura de patrón
   * --------------------------------------------------------------- */

  .pattern-preview-card {
    display: grid;
    grid-template-columns: 120px minmax(0, 1fr);
    align-items: center;
    gap: 1rem;
    padding: 0.8rem;
    border: 1px solid color-mix(in srgb, var(--border) 72%, transparent);
    border-radius: 15px;
    background:
      radial-gradient(160px 120px at 12% 0%,
        color-mix(in srgb, var(--accent) 7%, transparent), transparent 75%),
      color-mix(in srgb, var(--page-to) 40%, transparent);
  }

  .pattern-preview {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 120px;
    height: 104px;
    border-radius: 11px;
    background:
      linear-gradient(135deg, var(--page-from), var(--page-to));
    border: 1px solid color-mix(in srgb, var(--border) 60%, transparent);
    overflow: hidden;
  }

  .pattern-grid {
    display: grid;
    gap: 1px;
  }

  .p-cell {
    border-radius: 2px;
    background: transparent;
  }

  .p-cell.on {
    background: var(--accent);
    box-shadow: 0 0 5px color-mix(in srgb, var(--accent) 68%, transparent);
  }

  .pattern-info {
    min-width: 0;
  }

  .pattern-category {
    display: inline-block;
    margin-bottom: 0.35rem;
    color: var(--accent);
    font-size: 0.58rem;
    font-weight: 800;
    letter-spacing: 0.12em;
    text-transform: uppercase;
  }

  .pattern-info p {
    margin: 0 0 0.45rem;
    color: var(--muted);
    font-size: 0.73rem;
    line-height: 1.5;
  }

  .pattern-meta {
    color: color-mix(in srgb, var(--muted) 76%, transparent);
    font-family: "Space Grotesk", monospace;
    font-size: 0.61rem;
    letter-spacing: 0.02em;
  }

  .field-note {
    margin: -0.15rem 0 0.3rem;
    color: color-mix(in srgb, var(--muted) 76%, transparent);
    font-size: 0.67rem;
    line-height: 1.45;
  }

  .range-labels {
    display: flex;
    justify-content: space-between;
    margin-top: -0.45rem;
    color: color-mix(in srgb, var(--muted) 64%, transparent);
    font-size: 0.61rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
  }

  .app-footer {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.7rem;
    margin-top: 2rem;
    padding-bottom: 0.5rem;
    color: color-mix(in srgb, var(--muted) 54%, transparent);
    font-size: 0.61rem;
    font-weight: 700;
    letter-spacing: 0.13em;
    text-transform: uppercase;
  }

  .footer-separator {
    width: 16px;
    height: 1px;
    background: color-mix(in srgb, var(--muted) 35%, transparent);
  }

  /* ---------------------------------------------------------------
   * Widgets de Streamlit
   * --------------------------------------------------------------- */

  label[data-testid="stWidgetLabel"] p {
    color: var(--muted) !important;
    font-size: 0.62rem !important;
    font-weight: 800 !important;
    letter-spacing: 0.12em !important;
    text-transform: uppercase !important;
  }

  [data-testid="stCaptionContainer"] p {
    color: color-mix(in srgb, var(--muted) 78%, transparent) !important;
    font-size: 0.68rem !important;
    line-height: 1.5 !important;
  }

  [data-testid="stSelectbox"] > div > label,
  [data-testid="stSlider"] > label,
  [data-testid="stButtonGroup"] > label {
    margin-bottom: 0.1rem !important;
  }

  [data-testid="stSelectbox"] [role="group"] {
    min-height: 43px !important;
    padding: 0 0.4rem 0 0.65rem !important;
    border: 1px solid color-mix(in srgb, var(--border) 88%, transparent) !important;
    border-radius: 11px !important;
    background: color-mix(in srgb, var(--surface-raised) 56%, transparent) !important;
    box-shadow: none !important;
    color-scheme: dark !important;
    transition: border-color 160ms ease, box-shadow 160ms ease !important;
  }

  [data-testid="stSelectbox"] [role="group"]:hover {
    border-color: color-mix(in srgb, var(--accent) 38%, var(--border)) !important;
  }

  [data-testid="stSelectbox"] [role="group"]:focus-within {
    border-color: color-mix(in srgb, var(--accent) 58%, var(--border)) !important;
    box-shadow: 0 0 0 3px color-mix(in srgb, var(--accent) 10%, transparent) !important;
  }

  [data-testid="stSelectbox"] input[role="combobox"] {
    min-height: 41px !important;
    padding: 0 !important;
    border: 0 !important;
    background: transparent !important;
    color: var(--text) !important;
    caret-color: var(--accent) !important;
    font-size: 0.82rem !important;
    font-weight: 600 !important;
    box-shadow: none !important;
  }

  [data-testid="stSelectbox"] button {
    color: var(--muted) !important;
  }

  [data-testid="stSelectbox"] svg {
    color: var(--muted) !important;
    fill: currentColor !important;
  }

  [role="listbox"] {
    padding: 0.35rem !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    background: var(--surface-raised) !important;
    color: var(--text) !important;
    box-shadow: 0 22px 50px -22px #000 !important;
  }

  [role="option"] {
    padding: 0.55rem 0.65rem !important;
    border-radius: 8px !important;
    color: var(--text) !important;
    font-size: 0.8rem !important;
    font-weight: 600 !important;
  }

  [role="option"]:hover,
  [role="option"][aria-selected="true"] {
    background: color-mix(in srgb, var(--accent) 10%, transparent) !important;
    color: var(--accent) !important;
  }

  [data-testid="stSlider"] [role="group"] {
    padding-top: 0.25rem !important;
    padding-bottom: 0 !important;
  }

  [data-testid="stSlider"] [role="group"] [style*="transform"] {
    width: 15px !important;
    height: 15px !important;
    border: 2px solid var(--page-to) !important;
    background: var(--accent) !important;
    box-shadow:
      0 0 0 1px var(--accent),
      0 0 15px color-mix(in srgb, var(--accent) 40%, transparent) !important;
  }

  [data-testid="stSlider"] [role="group"] > div > div:first-child {
    background: color-mix(in srgb, var(--border) 90%, transparent) !important;
  }

  [data-testid="stSlider"] [data-testid="stSliderThumbValue"] {
    color: var(--accent) !important;
    font-size: 0.68rem !important;
    font-weight: 800 !important;
  }

  [data-testid="stSlider"] [data-testid="stSliderThumbValue"] p {
    color: var(--accent) !important;
    font-family: "Space Grotesk", monospace !important;
    font-size: 0.7rem !important;
    font-weight: 700 !important;
  }

  [data-testid="stSlider"] [data-testid="stSliderTickBar"] {
    display: none !important;
  }

  [data-testid="stButton"] > button,
  button[data-testid^="stBaseButton-"] {
    width: 100%;
    min-height: 43px;
    padding: 0.5rem 0.72rem;
    border: 1px solid color-mix(in srgb, var(--border) 92%, transparent) !important;
    border-radius: 11px !important;
    background: color-mix(in srgb, var(--surface-raised) 62%, transparent) !important;
    color: var(--text) !important;
    font-family: "Manrope", sans-serif;
    font-size: 0.78rem;
    font-weight: 700;
    box-shadow: none !important;
    transition:
      transform 150ms ease,
      border-color 150ms ease,
      background 150ms ease,
      color 150ms ease;
  }

  [data-testid="stButton"] > button:hover,
  button[data-testid^="stBaseButton-"]:hover {
    border-color: color-mix(in srgb, var(--accent) 38%, var(--border)) !important;
    background: color-mix(in srgb, var(--accent) 7%, var(--surface-raised)) !important;
    color: var(--text) !important;
    transform: translateY(-1px);
  }

  [data-testid="stButton"] > button:focus-visible,
  button[data-testid^="stBaseButton-"]:focus-visible {
    outline: none;
    box-shadow: 0 0 0 3px color-mix(in srgb, var(--accent) 24%, transparent) !important;
  }

  [data-testid="stButton"] > button[data-testid="stBaseButton-primary"],
  button[data-testid="stBaseButton-primary"],
  button[kind="primary"] {
    border-color: transparent !important;
    background: var(--accent) !important;
    color: var(--accent-ink) !important;
    box-shadow: 0 10px 26px -13px color-mix(in srgb, var(--accent) 64%, transparent) !important;
  }

  [data-testid="stButton"] > button[data-testid="stBaseButton-primary"]:hover,
  button[data-testid="stBaseButton-primary"]:hover,
  button[kind="primary"]:hover {
    background: color-mix(in srgb, var(--accent) 88%, white) !important;
    color: var(--accent-ink) !important;
    transform: translateY(-1px);
  }

  [data-testid="stButton"] > button:disabled,
  button[data-testid^="stBaseButton-"]:disabled {
    opacity: 0.4 !important;
    cursor: not-allowed !important;
    transform: none !important;
    filter: saturate(0.6);
    background: color-mix(in srgb, var(--surface-raised) 46%, transparent) !important;
    border-color: color-mix(in srgb, var(--border) 64%, transparent) !important;
    color: var(--muted) !important;
    box-shadow: none !important;
  }

  [data-testid="stButton"] button p {
    font-size: 0.76rem !important;
    font-weight: 700 !important;
    white-space: nowrap;
  }

  [data-testid="stButton"] button span[data-testid="stIconMaterial"] {
    font-size: 1.08rem !important;
  }

  [data-testid="stButton"] button > div,
  [data-testid="stButton"] button span[data-has-shortcut] {
    gap: 0.4rem !important;
  }

  [data-testid="stButton"] button svg {
    color: currentColor !important;
  }

  [data-testid="stButtonGroup"] {
    padding: 3px;
    border: 1px solid color-mix(in srgb, var(--border) 84%, transparent);
    border-radius: 11px;
    background: color-mix(in srgb, var(--surface-raised) 42%, transparent);
  }

  [data-testid="stButtonGroup"] button {
    min-height: 34px;
    border: 0 !important;
    border-radius: 8px !important;
    background: transparent !important;
    color: var(--muted) !important;
    font-size: 0.72rem !important;
    font-weight: 700 !important;
    box-shadow: none !important;
    transition: background 140ms ease, color 140ms ease;
  }

  [data-testid="stButtonGroup"] button[aria-pressed="true"],
  [data-testid="stButtonGroup"] button[data-selected="true"] {
    background: color-mix(in srgb, var(--accent) 12%, transparent) !important;
    color: var(--accent) !important;
    box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--accent) 22%, transparent) !important;
  }

  [data-testid="stToast"] {
    border: 1px solid var(--border) !important;
    border-radius: 14px !important;
    background: var(--surface-raised) !important;
    color: var(--text) !important;
    box-shadow: 0 24px 50px -24px #000 !important;
  }

  [data-testid="stToast"] p {
    color: var(--text) !important;
    font-size: 0.8rem !important;
  }

  hr {
    border-color: var(--border) !important;
  }

  /* ---------------------------------------------------------------
   * Responsive
   * --------------------------------------------------------------- */

  @media (max-width: 1100px) {
    .st-key-game-actions [data-testid="stHorizontalBlock"] {
      flex-wrap: nowrap !important;
      gap: 0.3rem !important;
    }

    .st-key-game-actions [data-testid="stColumn"] {
      width: auto !important;
      min-width: 0 !important;
      flex: 1 1 0 !important;
    }

    .st-key-game-actions [data-testid="stButton"] button {
      min-height: 39px !important;
      padding: 0.32rem 0.15rem !important;
    }

    .st-key-game-actions [data-testid="stButton"] button span[data-has-shortcut] > span:first-child {
      display: none !important;
    }

    .st-key-game-actions [data-testid="stButton"] button p {
      font-size: 0.68rem !important;
    }
  }

  @media (max-width: 1024px) {
    .rule-card { display: none; }

    /* En tablet, el tablero y los controles ocupan el ancho completo. */
    .st-key-main-layout [data-testid="stHorizontalBlock"]:has(.st-key-game-shell) {
      flex-wrap: wrap !important;
      gap: 1.15rem !important;
    }

    .st-key-main-layout [data-testid="stHorizontalBlock"]:has(.st-key-game-shell) > [data-testid="stColumn"] {
      width: 100% !important;
      min-width: 0 !important;
      flex: 1 1 100% !important;
    }
  }

  @media (max-width: 900px) {
    .hero {
      align-items: flex-start;
      flex-direction: column;
      padding-top: 0.4rem;
    }

    .status-chip {
      flex: 1 1 auto;
      justify-content: center;
      min-height: 43px;
    }
  }

  @media (max-width: 640px) {
    .block-container {
      padding-left: 0.8rem;
      padding-right: 0.8rem;
    }

    .hero { padding-bottom: 1.2rem; }
    .hero-sub { font-size: 0.88rem; }
    .hud { gap: 0.34rem; }
    .hud-stat {
      flex: 1 1 0;
      min-width: 0;
      padding: 0.5rem 0.55rem;
    }
    .hud-value { font-size: 1.12rem; }
    .status-chip { order: 4; flex-basis: 100%; min-height: 37px; }
    .st-key-game-actions [data-testid="stButton"] button {
      min-height: 38px !important;
      padding: 0.28rem 0.08rem !important;
    }
    .st-key-game-actions [data-testid="stButton"] button p {
      font-size: 0.62rem !important;
    }
    .pattern-preview-card { grid-template-columns: 96px minmax(0, 1fr); gap: 0.75rem; }
    .pattern-preview { width: 96px; height: 88px; }
    .pattern-grid { transform: scale(0.85); }
    .board-hint-engine { display: none; }
    .board-hint { justify-content: center; }
    [data-testid="stButton"] button p { font-size: 0.69rem !important; }
  }

  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
      animation-duration: 0.01ms !important;
      animation-iteration-count: 1 !important;
      transition-duration: 0.01ms !important;
    }
  }
</style>
"""
