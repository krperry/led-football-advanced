"""The original: running, passing, kicking, downs and time."""
import pygame
import pytest
from helpers import heard, make_app, run_for

from classic import (CATCH, DEAD, DEFENSE, KICKOFF, LINE, LIVE, OVER, PASS,
                     QB, SET, SWEEP, Football)


def lined_up(ball=30, **how):
    game = Football(**how)
    game.possession(0, ball)
    game.state = DEAD
    game.set_up()
    game.take_events()
    return game


def live(ball=30, defense=((9, 0),), **how):
    """A play has begun, and nobody else moves."""
    game = lined_up(ball, **how)
    game.state, game.wait, game.run_wait = LIVE, 99, 99
    game.defense = list(defense)
    return game


def kinds(game):
    return [event[0] for event in game.take_events()]


def test_home_kicks_off_and_visitor_catches():
    results = set()
    for seed in range(60):
        game = Football(seed=seed)
        assert game.state == KICKOFF and game.team == 0
        game.kick()
        assert game.state == SWEEP
        game.update(2)
        assert game.team == 1
        results.add(game.state)
        if game.state == DEAD:           # a touchback
            assert game.ball == 20
    assert results == {CATCH, DEAD}


def test_the_formation():
    game = lined_up()
    assert game.at == QB and tuple(game.defense) == DEFENSE
    assert game.yard == game.ball == 30


def test_one_press_is_one_yard_and_the_field_goes_on():
    game = live(defense=())
    for _ in range(8):
        game.run(1)
    assert game.yard == 38 and game.at[0] == 0     # the next ten yards
    game.run(-1)
    assert game.yard == 37 and game.at[0] == 9


def test_the_sides_are_the_edge():
    game = live()
    game.run(0, 1)
    game.run(0, 1)
    assert game.at[1] == 2 and kinds(game)[-1] == "edge"


def test_running_into_a_defender_is_a_tackle_and_a_down():
    game = live(defense=((3, 1),))
    game.run(1)
    assert game.state == DEAD and game.down == 2 and game.ball == 30


def test_ten_yards_are_a_first_down():
    game = live(defense=((9, 1),))
    game.target = 34
    for _ in range(7):
        game.run(1)
    assert game.down == 1 and game.ball == 36 and game.to_go == 10


def test_the_fourth_down_gives_the_ball_away():
    game = live(defense=((4, 1),))
    game.down = 4
    game.run(1)
    game.run(1)
    assert game.team == 1 and game.ball == 69 and game.down == 1


def test_a_touchdown_is_seven_and_a_kickoff_follows():
    game = live(98, defense=())
    game.run(1)
    game.run(1)
    assert game.scores == [7, 0]
    game.set_up()
    assert game.state == KICKOFF and game.team == 0


def test_a_safety():
    game = live(1, defense=((0, 1),))
    game.run(-1)
    game.run(-1)
    assert game.scores == [0, 2]
    game.set_up()
    assert game.state == KICKOFF


@pytest.mark.parametrize("receiver, defense, result", [
    ((6, 1), ((4, 0),), "caught"),
    ((6, 1), ((4, 1),), "intercepted"),
    ((6, 1), ((8, 1),), "caught"),
    ((6, 2), ((4, 0),), "incomplete"),
    ((6, 1), ((LINE, 1),), "caught")])       # he has crossed the line
def test_passes(receiver, defense, result):
    game = live(defense=defense)
    game.at = 0, 1
    game.receiver = receiver
    assert game.open == (result == "caught")
    game.throw()
    assert game.state == PASS
    game.update(1.2)
    assert result in kinds(game)
    if result == "caught":
        assert game.yard == 34 and not game.can_pass
    elif result == "incomplete":
        assert game.down == 2 and game.ball == 30
    else:
        assert game.team == 1


def test_no_pass_from_past_the_line_or_before_the_play():
    game = lined_up()
    game.throw()
    assert game.state == SET and "no pass" in kinds(game)
    game = live(defense=())
    game.receiver = 6, 1
    game.run(1)
    game.throw()
    assert game.state == LIVE


def test_a_punt_goes_to_the_other_side():
    game = lined_up(30)
    game.kick()
    assert game.kind == "punt"
    game.update(2)
    assert game.team == 1 and 100 - game.ball in range(55, 91)


def test_field_goals_need_two_steps_back_and_enough_length():
    game = live(95, defense=())
    game.kick()
    assert game.state == LIVE and "no kick" in kinds(game)
    game.run(-1)
    game.run(-1)
    game.kick()
    assert game.kind == "field goal"
    game.update(2)
    assert game.scores == [3, 0]         # 15 yards always are enough
    game = live(35, defense=())
    game.run(-1)
    game.run(-1)
    game.kick()
    game.update(2)
    assert game.scores == [0, 0] and (game.team, game.ball) == (1, 20)


def test_the_defense_takes_single_steps_and_sometimes_waits():
    game = lined_up(seed=2)
    game.run(-1)
    before = list(game.defense)
    for _ in range(12):
        game.wait = 0.001
        game.tick()
        if game.state != LIVE:
            break
        moved = [abs(a[0] - b[0]) + abs(a[1] - b[1])
                 for a, b in zip(before, game.defense)]
        assert sum(moved) <= 1
        assert len(set(game.defense)) == 5
        before = list(game.defense)


def test_the_clock_runs_only_in_a_play_and_the_play_is_finished():
    game = lined_up()
    game.update(5)
    assert game.clock == 15
    game = live(defense=((9, 1),))
    game.clock = 0.05
    game.update(1)
    assert game.state == LIVE and "buzzer" in kinds(game)
    game.at = 8, 1
    game.run(1)
    assert game.quarter == 2 and game.clock == 15


def test_visitor_kicks_off_in_the_second_half():
    game = live(defense=((3, 1),))
    game.quarter, game.clock = 2, 0.0
    game.run(1)
    game.set_up()
    assert game.quarter == 3 and game.state == KICKOFF and game.team == 1


def test_a_whole_game_ends():
    game = Football("level 2, PRO 2", (0, 1), 3)
    while game.state != OVER:
        game.update(5)
        assert game.ticks < 600_000
    assert game.quarter == 4


def test_a_player_who_only_listens_gains_ground(tmp_path):
    """The bot steps back twice, waits for the two bells of an open pass,
    then runs where its lane is clear. It knows only what it hears."""
    app = make_app(tmp_path)
    app.welcoming = False
    gains = []
    for seed in range(12):
        app.start_play("The original game", seed)
        game = app.now.game
        game.possession(0, 30)
        game.state = DEAD
        app.key(pygame.K_s)
        assert "First down, 10 to go" in app.spoken[-1]
        app.key(pygame.K_LEFT)
        app.key(pygame.K_LEFT)
        lanes: dict = {}                 # what it remembers of each lane
        for step in range(300):
            app.played.clear()
            run_for(app, 0.12)
            if game.state == PASS:
                continue
            if game.state != LIVE:
                break
            for sound in app.played:
                if sound[1] == "defender":
                    lanes[0] = sound[2], step
                elif sound[1] == "clear":
                    lanes[0] = 9, step
                elif sound[1] == "beside":
                    lanes[1 if sound[3] else -1] = sound[2], step
            if heard(app, "open_pass"):
                app.key(pygame.K_p)
                continue
            known = {lane: far if step - when < 8 else 9
                     for lane, (far, when) in lanes.items()}
            mine = known.get(0, 0)
            best = max((way for way in (1, -1) if 0 <= game.at[1] + way < 3),
                       key=lambda way: known.get(way, 9))
            if mine >= 3:
                app.key(pygame.K_RIGHT)
                lanes[0] = mine - 1, step
            elif known.get(best, 9) > mine:
                app.key(pygame.K_UP if best > 0 else pygame.K_DOWN)
                lanes.clear()
        gains.append(game.longest)
    assert sum(gains) / len(gains) > 6


def test_the_handheld_says_what_happens(tmp_path):
    app = make_app(tmp_path)
    app.start_play("The original game", 1)
    app.key(pygame.K_RIGHT)
    assert "K" in app.spoken[-1]
    app.key(pygame.K_SPACE)
    assert heard(app, "charge")
    run_for(app, 3)
    assert "The computer has the ball" in " ".join(app.spoken)
