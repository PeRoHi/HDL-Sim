"""Legacy /api/projects was removed; ensure routes are gone."""

from __future__ import annotations

from hdl_sim.web.app import create_app


def test_legacy_projects_routes_absent() -> None:
    app = create_app()
    paths = {getattr(r, "path", None) for r in app.routes}
    assert "/api/projects" not in paths
    assert "/api/projects/{project_name}" not in paths
