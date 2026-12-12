# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Lightweight dynamic workflow routing for the CLI agent."""

from cli.workflows.models import WorkflowContext
from cli.workflows.router import route_workflow

__all__ = ["WorkflowContext", "route_workflow"]
