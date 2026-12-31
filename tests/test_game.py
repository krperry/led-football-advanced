"""The new games: plays, routes, passes, kicks and the safety."""
import pygame
import pytest
from helpers import heard, make_app, run_for

from fields import PEOPLE, TWO
from game import (GOAL, HUDDLE, LIVE, LONG, METER, OVER, PASS, RUN, SET,
                  SHORT, START, YOU, Gridiron)


def snapped(play=SHORT, kind="game", **how):
    game = Gridiron(kind, **how)
    game.call(play)
    game.snap()
    game.take_events()
    return game


def kinds(game):
    return [event[0] for event in game.take_events()]


def test_a_play_is_chosen_then_snapped():
    game = Gridiron()
    assert game.state == HUDDLE and game.spot == START
    game.call(LONG)
    assert game.state == SET and set(game.routes) == {"streak", "post"}
    game.call(SHORT)                     # changed at the line
    assert set(game.routes) == {"slant", "hook"}
    game.snap()
    assert game.state == LIVE


def test_receivers_run_their_routes():
    game = snapped(kind="open")
    ends = [game.later(i, 99) for i in (0, 1)]
    game.update(3)
    assert game.receivers == ends
    assert all(0 <= y < 7 for _, y in ends)


def test_the_ball_meets_an_open_receiver():
    for seed in range(12):
        for wait in (0.1, 0.7, 1.5):
            game = snapped(LONG if seed % 2 else SHORT, "open", seed=seed)
            game.update(wait)
            game.throw(seed % 2)
            assert game.state == PASS
            game.update(3)
            assert ("try", "caught") in game.events


def test_a_defender_beside_the_catch_may_stop_it():
    results = set()
    for seed in range(60):
        game = snapped(seed=seed)
        game.defense = [(40, 0)] * 5
        target, _ = game.aim(0)
        game.throw(0)
        game.defense[0] = target[0] + 1, target[1]
        game.waits = [9] * 5
        game.update(1.5)
        results |= {k for k in kinds(game)
                    if k in ("caught", "incomplete", "intercepted")}
    assert results == {"caught", "incomplete", "intercepted"}


def test_no_pass_past_the_line_nor_twice():
    game = snapped(kind="game")
    game.defense = [(45, 6)] * 5
    game.holder = game.spot + 1, 3
    game.throw(0)
    assert game.state == LIVE and "no pass" in kinds(game)


def test_downs_and_first_downs():
    game = snapped(RUN)
    game.holder = START + 2, 3
    game.tackled()
    assert game.down == 2 and game.to_go == 6
    game.call(RUN)
    game.snap()
    game.holder = START + 6, 3
    game.tackled()
    assert game.down == 1 and game.to_go == 10


def test_touchdown_and_safety():
    game = snapped(RUN)
    game.holder, game.defense = (GOAL - 1, 3), []
    game.hold(0, (1, 0))
    assert game.scores == [7, 0] and game.team == 1
    game = snapped(RUN)
    game.holder = 0, 3
    game.tackled()
    assert game.scores == [0, 2]


@pytest.mark.parametrize("light, good", [(3, False), (6, True), (9, True),
                                         (10, False)])
def test_field_goals_by_the_meter(light, good):
    game = Gridiron()
    game.possession(0, 38)
    game.kick()
    assert game.state == METER and game.needed == 5
    game.light = light
    game.kick()
    assert game.scores == [3 * good, 0] and game.team == 1


def test_a_punt():
    game = Gridiron()
    game.kick()
    game.light = 8
    game.kick()
    assert game.team == 1 and game.spot == GOAL - START - 24


def test_a_person_is_the_safety_when_the_computer_attacks():
    game = Gridiron(robots=(1,))
    game.possession(1, 20)
    game.call(RUN)
    game.snap()
    game.waits = [99] * 5
    before = game.defense[YOU]
    game.robot_wait = 99
    game.hold(0, (-1, 0))
    assert game.defense[YOU] == (before[0] - 1, before[1])
    game.defense[YOU] = game.holder[0] + 1, game.holder[1]
    game.update(0.3)
    assert "tackled" in kinds(game)


def test_overtime_gives_both_sides_a_chance():
    game = Gridiron("overtime")
    game.call(RUN)
    game.snap()
    game.holder = GOAL, 3
    game.touchdown()
    assert game.state != OVER and game.team == 1 and game.spot == 38
    game.down = 4
    game.call(RUN)
    game.snap()
    game.holder = 38, 3
    game.tackled()
    assert game.state == OVER


@pytest.mark.parametrize("kind", ["game", "drill", "overtime", "open",
                                  "passing", "defending"])
def test_whole_games_end(kind):
    game = Gridiron(kind, 30, 1, (0, 1), 2)
    while game.state != OVER:
        game.update(5)
        assert game.ticks < 400_000


def test_a_player_who_only_listens_completes_passes(tmp_path):
    """The bot throws when it hears the high note of an open receiver."""
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_play("Passing practice", 8)
    game = app.now.game
    while game.state != OVER:
        app.key(pygame.K_3)
        app.key(pygame.K_SPACE)
        app.played.clear()
        for _ in range(60):
            run_for(app, 0.1)
            open_ones = [e[2] for e in heard(app, "target") if e[4]]
            if game.state != LIVE:
                break
            if open_ones:
                app.key((pygame.K_g, pygame.K_b)[open_ones[-1]])
                app.played.clear()
        run_for(app, 2)
    assert game.good >= 4


def test_held_arrows_run_and_two_players_share_the_keys(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option(PEOPLE, TWO)
    app.start_play("Full game", 1)
    app.key(pygame.K_1)
    app.key(pygame.K_SPACE)
    game = app.now.game
    start, safety = game.holder, game.defense[YOU]
    game.waits = [99] * 5
    app.key(pygame.K_RIGHT)
    app.key(pygame.K_a)
    run_for(app, 0.6)
    assert game.holder[0] >= start[0] + 3
    assert game.defense[YOU][0] <= safety[0] - 3
    app.key_up(pygame.K_RIGHT)
    place = game.holder
    run_for(app, 0.4)
    assert game.holder == place


@pytest.mark.parametrize("key, who", [
    (pygame.K_t, None), (pygame.K_p, None), (pygame.K_SPACE, None),
    (pygame.K_g, 0), (pygame.K_b, 1)])
@pytest.mark.parametrize("chosen", [0, 1])
def test_the_left_hand_throws(tmp_path, monkeypatch, key, who, chosen):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_play("Passing practice", 8)
    game = app.now.game
    app.key(pygame.K_3)
    app.key(pygame.K_SPACE)
    run_for(app, 0.3)
    game.chosen = chosen
    thrown = []
    real = game.throw
    monkeypatch.setattr(game, "throw", lambda *a: (thrown.append(a),
                                                   real(*a)))
    app.key(key)
    assert thrown == [() if who is None else (who,)]
    assert game.state != LIVE or game.chosen == (chosen if who is None
                                                 else who)
