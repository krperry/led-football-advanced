"""The keys for the left hand, and the old ones that still work."""
import pygame
import pytest
from helpers import make_app

from fields import ONE, PEOPLE

NEWER = "Full game"


def start(tmp_path, line, two=False):
    app = make_app(tmp_path)
    app.welcoming = False
    if two:
        app.chosen[PEOPLE] = next(value for value in app.options[PEOPLE][0]
                                  if value != ONE)
    app.start_play(line, 5)
    return app


def said(app, key):
    app.key(getattr(pygame, f"K_{key}"))
    return app.spoken[-1]


def test_questions(tmp_path):
    app = start(tmp_path, NEWER)
    assert said(app, "w") == said(app, "y") == app.now.down_text()
    assert said(app, "f") == said(app, "l") == app.now.route_text()


def test_with_two_players_w_runs_and_y_asks(tmp_path):
    app = start(tmp_path, NEWER, two=True)
    count = len(app.spoken)
    app.key(pygame.K_w)
    assert len(app.spoken) == count
    assert said(app, "y") == app.now.down_text()
    assert said(app, "f") == app.now.route_text()
