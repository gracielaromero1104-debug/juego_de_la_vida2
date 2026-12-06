"""Paletas y estilos visuales del tablero."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Palette:
    key: str
    label: str
    description: str
    page_from: str
    page_to: str
    panel: str
    panel_raised: str
    border: str
    text: str
    muted: str
    accent: str
    accent_ink: str
    cell_birth: str
    cell_mature: str
    grid: str
    board_from: str
    board_to: str


PALETTES: dict[str, Palette] = {
    palette.key: palette
    for palette in (
        Palette(
            key="aurora",
            label="Aurora",
            description="Verde menta sobre un bosque nocturno.",
            page_from="#061B16",
            page_to="#030A08",
            panel="#0A1E18",
            panel_raised="#102820",
            border="#1E3D33",
            text="#F2FFF9",
            muted="#8FAB9F",
            accent="#60F0C0",
            accent_ink="#03140F",
            cell_birth="#D7FFEF",
            cell_mature="#2DE0A5",
            grid="#17362C",
            board_from="#071C15",
            board_to="#030F0B",
        ),
        Palette(
            key="plasma",
            label="Plasma",
            description="Magenta eléctrico con pulsos de luz.",
            page_from="#180A17",
            page_to="#080408",
            panel="#221021",
            panel_raised="#2D162A",
            border="#4B2745",
            text="#FFF4FC",
            muted="#B69CAC",
            accent="#FF7AD9",
            accent_ink="#240918",
            cell_birth="#FFD9F3",
            cell_mature="#F050B8",
            grid="#3D1E38",
            board_from="#190B18",
            board_to="#090409",
        ),
        Palette(
            key="solar",
            label="Solar",
            description="Ámbar cálido sobre ceniza volcánica.",
            page_from="#1B1206",
            page_to="#090501",
            panel="#241A0C",
            panel_raised="#2F2210",
            border="#50401D",
            text="#FFF8E8",
            muted="#B9A57E",
            accent="#FFD166",
            accent_ink="#1E1404",
            cell_birth="#FFF4C3",
            cell_mature="#F2A93B",
            grid="#3F3115",
            board_from="#1C1307",
            board_to="#0A0602",
        ),
        Palette(
            key="glacier",
            label="Glaciar",
            description="Hielo cian sobre un océano profundo.",
            page_from="#061522",
            page_to="#030911",
            panel="#0B1D2E",
            panel_raised="#10263A",
            border="#24455D",
            text="#F3FAFF",
            muted="#8EA8BC",
            accent="#72D8FF",
            accent_ink="#04141E",
            cell_birth="#D9F8FF",
            cell_mature="#40B5E8",
            grid="#18374A",
            board_from="#081825",
            board_to="#030B12",
        ),
        Palette(
            key="grafito",
            label="Grafito",
            description="Blanco nítido, sin distracciones.",
            page_from="#0B0C0F",
            page_to="#050506",
            panel="#14161B",
            panel_raised="#1B1E24",
            border="#2D323B",
            text="#F5F7FA",
            muted="#9AA3B0",
            accent="#E6EDF3",
            accent_ink="#0A0C0F",
            cell_birth="#FFFFFF",
            cell_mature="#99A5B4",
            grid="#262B33",
            board_from="#111318",
            board_to="#08090A",
        ),
    )
}

DEFAULT_PALETTE = "aurora"

CELL_STYLES: dict[str, str] = {
    "rounded": "Redondeadas",
    "square": "Cuadradas",
    "dots": "Puntos",
}

DEFAULT_CELL_STYLE = "rounded"


def get_palette(key: str | None) -> Palette:
    """Devuelve una paleta válida, con Aurora como respaldo."""
    return PALETTES.get(key or "", PALETTES[DEFAULT_PALETTE])


def component_palette(palette: Palette) -> dict[str, str]:
    """Subconjunto de colores que necesita el componente de canvas."""
    return {
        "boardFrom": palette.board_from,
        "boardTo": palette.board_to,
        "grid": palette.grid,
        "cellBirth": palette.cell_birth,
        "cellMature": palette.cell_mature,
        "accent": palette.accent,
        "border": palette.border,
        "text": palette.text,
    }
