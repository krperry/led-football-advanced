"""Draws LED Football Advanced: the handheld of 1978, and the new field."""
import pygame

import classic
import game as rules
from device import CYAN, GREEN, Device
from panel import BLACK, RED, WHITE, YELLOW
from players import OVER

FIELD_GREEN = (30, 104, 58)


class Board(Device):
    CASE, TRIM = (34, 60, 48), (226, 220, 190)

    # ---- the original ----------------------------------------------------
    def handheld(self, surface, game, names) -> None:
        self.body(surface, (110, 140, 980, 550), (232, 226, 206), radius=36)
        ink = WHITE if self.contrast else (28, 60, 44)
        self.text(surface, "FOOTBALL 2", (600, 166), 28, ink)
        # the digits: the scores and the time, or the down
        self.lens(surface, (330, 188, 540, 84))
        side, yard = game.side_and_yard
        to_go = game.to_go
        for x, label, text in (
                (400, names[0], f"{game.scores[0]:2d}"),
                (520, "DOWN", f"{game.down}"),
                (600, "TO GO", f"{to_go if to_go is not None else '--'}"),
                (690, "YARD", f"{yard:2d}"),
                (800, names[1], f"{game.scores[1]:2d}")):
            self.text(surface, label, (x, 202), 13)
            self.segments_at(surface, (x, 240), str(text), 18)
        self.text(surface, f"QUARTER {game.quarter}", (200, 214), 18, ink)
        self.text(surface, f"TIME {int(game.clock * 10) / 10:g}",
                  (200, 240), 18, ink)
        self.text(surface, "HOME >" if side == 0 else "< VISITOR",
                  (990, 228), 18, ink)
        # the field
        left, top, wide, high = 170, 290, 86, 66
        area = pygame.Rect(left, top, classic.COLUMNS * wide,
                           classic.LANES * high)
        self.lens(surface, area.inflate(16, 16))
        pygame.draw.rect(surface, BLACK if self.contrast else FIELD_GREEN,
                         area)
        for column in range(classic.COLUMNS + 1):
            pygame.draw.line(surface, WHITE, (left + column * wide, top),
                             (left + column * wide, area.bottom),
                             4 if column in (0, classic.COLUMNS) else 1)

        def at(place):
            column, lane = place
            if game.team == 1:
                column = classic.COLUMNS - 1 - column
            return (left + column * wide + wide // 2,
                    top + (classic.LANES - 1 - lane) * high + high // 2)
        state = game.state
        if state in (classic.SET, classic.LIVE, classic.PASS):
            for place in game.defense:
                self.light(surface, at(place), "bars", RED, 12)
        if state in (classic.SET, classic.LIVE, classic.PASS,
                     classic.CATCH):
            self.light(surface, at(game.at), "dot", YELLOW, 14)
            if game.receiver:
                self.light(surface, at(game.receiver), "ring", CYAN, 13)
        if state == classic.PASS:
            self.light(surface, at(game.flight), "diamond", WHITE, 9)
        elif state in (classic.KICKOFF, classic.SWEEP):
            for place in ((1, 1), (0, 0), (0, 2)):
                self.light(surface, at(place), "ring", CYAN, 13)
            ball = game.ticks // 8 % classic.COLUMNS \
                if state == classic.SWEEP else 5
            self.light(surface, at((ball, 1)), "diamond", YELLOW, 11)
        # the keys
        y = 536
        for x, label, key in ((190, "STATUS\nS", pygame.K_s),
                              (320, "SCORE\nC", pygame.K_c),
                              (450, "KICK\nK", pygame.K_k),
                              (580, "PASS\nP", pygame.K_p)):
            self.key(surface, (x - 52, y + 28, 104, 62), label, key, size=18)
        for x, dy, label, key in ((800, 34, "<", pygame.K_LEFT),
                                  (900, 0, "UP", pygame.K_UP),
                                  (900, 68, "DOWN", pygame.K_DOWN),
                                  (1000, 34, ">", pygame.K_RIGHT)):
            self.key(surface, (x - 46, y + dy, 92, 54), label, key, size=18)

    # ---- the new games ---------------------------------------------------
    def field(self, surface, game, names, mine) -> None:
        left, top, wide, high = 76, 210, 75, 58
        first = max(-1, min(rules.GOAL + 2 - rules.SHOWN, min(
            game.spot - 3, 99) if game.state != rules.LIVE
            else max(game.spot - 3, game.holder[0] - 8)))
        area = pygame.Rect(left, top, rules.SHOWN * wide, rules.ROWS * high)
        pygame.draw.rect(surface, BLACK if self.contrast else FIELD_GREEN,
                         area)

        def at(place):
            column = place[0] - first
            if game.team == 1:
                column = rules.SHOWN - 1 - column
            return (left + column * wide + wide // 2,
                    top + (rules.ROWS - 1 - place[1]) * high + high // 2)

        def shown(place):
            return 0 <= place[0] - first < rules.SHOWN
        for x in range(first, first + rules.SHOWN):
            px, _ = at((x, 0))
            if x % 5 == 0:
                pygame.draw.line(surface, WHITE, (px, top),
                                 (px, area.bottom), 2)
                yard = min(x * 2, 100 - x * 2)
                self.text(surface, "GOAL" if yard == 0 else str(yard),
                          (px, area.bottom + 14), 16)
            if x in (game.target, rules.GOAL):
                pygame.draw.line(surface, YELLOW, (px, top),
                                 (px, area.bottom), 5)
        pygame.draw.rect(surface, WHITE, area, 3)
        if game.state in (rules.SET, rules.LIVE, rules.PASS):
            for i, place in enumerate(game.defense):
                if shown(place):
                    you = i == rules.YOU and game.you_defend
                    self.light(surface, at(place), "square" if you
                               else "bars", GREEN if you else RED, 13)
            for i, place in enumerate(game.receivers):
                if shown(place) and i != game.carrier:
                    self.light(surface, at(place), "ring", CYAN, 15)
                    if i == game.chosen and game.play != rules.RUN:
                        self.light(surface, at(place), "diamond", CYAN, 7)
                    if mine and game.can_pass and game.free(i):
                        self.text(surface, "OPEN", (
                            at(place)[0], at(place)[1] - 25), 16, YELLOW)
            if shown(game.holder):
                self.light(surface, at(game.holder), "dot", YELLOW, 15)
            if game.state == rules.PASS and shown(game.air):
                self.light(surface, at(game.air), "diamond", WHITE, 10)
        if game.state == rules.METER:
            for light in range(1, rules.LIGHTS + 1):
                box = (left + 180 + light * 62, 380, 50, 50)
                good = game.good_light(light)
                pygame.draw.rect(surface, self.lit(
                    YELLOW if good else RED) if light <= game.light
                    else BLACK, box)
                pygame.draw.rect(surface, WHITE if good else (90, 90, 90),
                                 box, 5 if good else 2)
        for x, name, score in ((170, names[0], game.scores[0]),
                               (1030, names[1], game.scores[1])):
            self.text(surface, name, (x, 146), 18)
            self.segments_at(surface, (x, 180), str(score), 18, RED)
        for i, (key, name) in enumerate((
                (pygame.K_1, "1  RUN"), (pygame.K_2, "2  SHORT"),
                (pygame.K_3, "3  LONG"), (pygame.K_k, "K  KICK"),
                (pygame.K_TAB, "TAB"), (pygame.K_SPACE, "SPACE"))):
            self.key(surface, (240 + i * 122, 642, 112, 44), name, key,
                     size=18)
        if game.state == OVER:
            self.text(surface, "GAME OVER", area.center, 50, YELLOW)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (30, 104, 58), (0, 0, 1024, 1024),
                     border_radius=180)
    for x in range(150, 1000, 181):
        pygame.draw.line(big, WHITE, (x, 60), (x, 964), 14)
    pygame.draw.ellipse(big, (150, 74, 34), (120, 300, 784, 424))
    pygame.draw.ellipse(big, WHITE, (120, 300, 784, 424), 18)
    pygame.draw.line(big, WHITE, (360, 512), (664, 512), 30)
    for x in range(400, 660, 74):
        pygame.draw.line(big, WHITE, (x, 452), (x, 572), 26)
    for x, y in ((170, 170), (860, 850)):
        pygame.draw.circle(big, RED, (x, y), 72)
