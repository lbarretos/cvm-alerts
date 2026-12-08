def test_archive_alert_appends_jsonl(tmp_path, monkeypatch):
    """Cada alerta entregue vira uma linha JSON, com resumo ou string vazia."""
    import json as _json
    import pandas as pd
    import ipe_watcher as w

    target = tmp_path / "ipe_alerts.jsonl"
    monkeypatch.setattr(w, "ALERTS_FILE", target)

    row = pd.Series({
        "ccvm": "20457", "TICKER": "SLCE3", "DENOM_CIA": "SLC AGRICOLA S.A.",
        "DT_REF": "08/12/2026 00:00:00", "CATEG_DOC": "Fato Relevante",
        "TIPO_DOC": "Fato Relevante", "ASSUNTO": "Aquisição", "VERS_DOC": "1",
        "Situacao": "Liberado", "LINK_DOC": "https://example/doc",
    })
    w.archive_alert(row, "resumo em tres topicos", "hash1")
    w.archive_alert(row, None, "hash2")

    lines = target.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 2
    first = _json.loads(lines[0])
    assert first["ticker"] == "SLCE3"
    assert first["categoria"] == "Fato Relevante"
    assert first["resumo"] == "resumo em tres topicos"
    assert _json.loads(lines[1])["resumo"] == ""
    assert first["archived_at"].endswith("+00:00")
