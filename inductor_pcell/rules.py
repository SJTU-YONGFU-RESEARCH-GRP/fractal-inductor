"""Export basic KLayout DRC rule decks for a Stackup preset."""

from __future__ import annotations

from pathlib import Path
from .stackup import GENERIC_2L_10U_1U, Stackup


def generate_klayout_drc_deck(stackup: Stackup = GENERIC_2L_10U_1U) -> str:
    """Generate a basic KLayout .drc script for the given 2-layer stackup."""
    m1 = stackup.get_layer(stackup.secondary_layer)
    m2 = stackup.get_layer(stackup.primary_layer)
    via = stackup.get_via()

    return f"""# Auto-generated KLayout DRC deck for {stackup.name}
report("{stackup.name} Basic DRC")

{m1.name.lower()} = input({m1.gds_layer}, {m1.gds_datatype})
{m2.name.lower()} = input({m2.gds_layer}, {m2.gds_datatype})
{via.name.lower()} = input({via.gds_layer}, {via.gds_datatype})

# Minimum width checks
{m1.name.lower()}.width({m1.min_width_um}.um).output("{m1.name}_MIN_WIDTH", "{m1.name} width < {m1.min_width_um} um")
{m2.name.lower()}.width({m2.min_width_um}.um).output("{m2.name}_MIN_WIDTH", "{m2.name} width < {m2.min_width_um} um")

# Minimum spacing checks
{m1.name.lower()}.space({m1.min_space_um}.um).output("{m1.name}_MIN_SPACE", "{m1.name} space < {m1.min_space_um} um")
{m2.name.lower()}.space({m2.min_space_um}.um).output("{m2.name}_MIN_SPACE", "{m2.name} space < {m2.min_space_um} um")

# Via spacing and metal enclosure checks
{via.name.lower()}.space({via.space_um}.um).output("{via.name}_MIN_SPACE", "{via.name} space < {via.space_um} um")
{via.name.lower()}.enclosing({m1.name.lower()}, {via.enclosure_um}.um).output("{via.name}_ENC_{m1.name}", "{via.name} enclosure by {m1.name} < {via.enclosure_um} um")
{via.name.lower()}.enclosing({m2.name.lower()}, {via.enclosure_um}.um).output("{via.name}_ENC_{m2.name}", "{via.name} enclosure by {m2.name} < {via.enclosure_um} um")
"""


def write_klayout_drc_deck(path: str | Path, stackup: Stackup = GENERIC_2L_10U_1U) -> Path:
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(generate_klayout_drc_deck(stackup), encoding="utf-8")
    return out
