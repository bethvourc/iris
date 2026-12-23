from __future__ import annotations

import json
from pathlib import Path

from iris.connectors import load_connectors


def test_malformed_connector_manifest_does_not_hide_the_others(tmp_path: Path) -> None:
    (tmp_path / "a_broken.json").write_text("{not json")
    (tmp_path / "b_good.json").write_text(json.dumps({"id": "good"}))

    connectors = load_connectors([tmp_path])

    assert [item.connector_id for item in connectors] == ["good"]
