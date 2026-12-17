"""What ROM Manager provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
    DashboardCard,
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="ROM Manager",
    dashboard=DashboardCard(
        widget_type="rom_manager",
        name="ROM Manager",
        category="Media",
        icon="gamepad-2",
        env_prefix="ROM_MANAGER",
    ),
)
