"""The job prompt only describes the Sign-in and Pay cards on an install that has them."""

import dataclasses

from concierge.core import settings


def _render(monkeypatch, tmp_path, **app):
    monkeypatch.setattr(settings, "RENDERED_DIR", tmp_path)
    cur = settings.current()
    return settings.render_prompt("job", dataclasses.replace(cur, app=dataclasses.replace(cur.app, **app))).read_text()


def test_without_the_cards_jobs_follow_the_repos_own_rules(monkeypatch, tmp_path):
    text = _render(monkeypatch, tmp_path, browser_state="", browser_cdp="")
    assert "Sign-in card first" not in text and "Pay card first" not in text
    assert "This install has no Sign-in card" in text and "install has no Pay card" in text
    assert "log each charge" in text and "{{" not in text.replace("{{CONCIERGE_BIN}}", "")


def test_with_the_cards_jobs_use_them(monkeypatch, tmp_path):
    text = _render(monkeypatch, tmp_path, browser_state="/run/x", browser_cdp="http://127.0.0.1:9222")
    assert "Sign-in card first" in text and "Pay card first" in text
    assert "no Sign-in card" not in text and "no Pay card" not in text
