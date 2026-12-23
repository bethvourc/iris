from __future__ import annotations

import json
from pathlib import Path

from iris.connectors import load_connectors
from iris.recipes import load_recipe_file


def test_malformed_connector_manifest_does_not_hide_the_others(tmp_path: Path) -> None:
    (tmp_path / "a_broken.json").write_text("{not json")
    (tmp_path / "b_good.json").write_text(json.dumps({"id": "good"}))

    connectors = load_connectors([tmp_path])

    assert [item.connector_id for item in connectors] == ["good"]


def test_malformed_recipe_file_is_logged(tmp_path: Path, monkeypatch) -> None:
    warnings: list[str] = []
    monkeypatch.setattr(
        "iris.recipes._LOG.warning", lambda msg, *args: warnings.append(msg % args)
    )
    path = tmp_path / "broken.json"
    path.write_text("{not json")

    assert load_recipe_file(path) == []
    assert len(warnings) == 1
    assert str(path) in warnings[0]
