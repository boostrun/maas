# Copyright 2026 Canonical Ltd.  This software is licensed under the
# GNU Affero General Public License version 3 (see the file LICENSE).

"""Add secure_boot and fde flags to nodes

Revision ID: 0027
Revises: 0026
Create Date: 2026-11-12 00:00:00.000000+00:00

"""

from typing import Sequence

from alembic import op  # type: ignore
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "0027"
down_revision: str | None = "0026"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column(
        "maasserver_node",
        sa.Column(
            "secure_boot",
            sa.Boolean(),
            nullable=False,
            server_default=sa.text("false"),
        ),
    )
    op.add_column(
        "maasserver_node",
        sa.Column(
            "fde",
            sa.Boolean(),
            nullable=False,
            server_default=sa.text("false"),
        ),
    )


def downgrade() -> None:
    op.drop_column("maasserver_node", "fde")
    op.drop_column("maasserver_node", "secure_boot")
