# Architecture

The design follows LED Baseball: a few flat files, with the rules apart from
everything else.

| File | Job |
|---|---|
| `classic.py` | the original: ten columns, three lanes, passes, kicks and the clock |
| `game.py` | the new games: plays, routes, coverage and the kick meter |
| `handheld.py` | keys, words and sounds of the original |
| `plays.py` | keys, words and sounds of the new games |
| `fields.py` | held arrows, sides and the round of guiding sounds |
| `main.py` | the menus, options and high scores |
| `players.py` | one running game, and the app around it |
| `engine.py` | the steady clock under the rules |
| `waves.py`, `sounds.py` | tools for sounds, and this game's sounds |
| `panel.py`, `device.py`, `picture.py` | lights, keys and cases, and this game's pictures |
| `gamemenu.py` | the main menu: games and options by type |
| `shell.py` | menus, speech, settings, sound channels, main loop |
| `together.py` | what the game shares with the pack: settings, reports, updates |
| `crashlog.py`, `speech.py`, `dialog.py`, `updates.py` | the log, safe speech, questions with buttons, new versions |

`engine.py`, `waves.py`, `panel.py`, `gamemenu.py`, `shell.py`, `players.py`,
`device.py`, `fields.py` and `tests/test_keys.py` are the same in all games
that have them. Each game has its own copy, so each stands alone.

## A running game

`App.PLAYS` maps every menu line that starts a game to a `Play` and its
settings. `App.now` is the one that runs. A `Play` holds the rules in
`self.game`. A key goes from `Shell` to `Play.press()`, which calls the rules.
The rules answer with events, and each `on_<event>` method makes sounds and
words. Events never change the rules.

## The original field

`classic.Football` counts columns from the offense's own side, so the same
rules serve both teams, and `picture.py` turns the lights round for Visitor.
`base` is the yard line of the first light. When the runner leaves the last
light, `base` grows by ten and the lights stay where they are.

A pass is settled light by light in `fly_on()`. `pass_ends()` uses the same
rule without moving the ball, and gives a blind player the two bells at the
moment when the picture shows an open lane.

Every defender's step is one random defender going one step nearer, as in LED
Football. The computer that plays Visitor calls the same methods as the keys.

## The new field

`game.Gridiron` counts squares of two yards from the offense's goal line. A
route is a list of steps. `aim()` finds where the ball and the receiver will
meet, and the pass flies there. Each defender beside that place may knock it
down or take it.

## The guide

`fields.FieldPlay` plays a round of short sounds, one after the other. The
Play lists them in `scene()`, again for each round, so they are never older
than one round. Sounds of the guide have their own channel and volume.

## Time

`update(seconds)` cuts time into steps of a hundredth of a second and calls
`tick()` for each. The rules never look at a clock, a key or a sound device.
So the same presses at the same steps with the same seed always give the same
game.

The main loop uses `time.perf_counter` and never catches up by more than a
tenth of a second. The picture is drawn at most 60 times a second, and only
when something has changed.

## Sound and speech

Each kind of sound has its own channel. A new sound takes the place of the old
one there, and nothing is queued. The channels in `App.ALWAYS` are the game
sounds. All others are for blind players. Each of the two has a switch of its
own. Results are spoken after their sounds. Questions are answered at once.

## Stopping

Losing the window, Escape and F1 stop the game. No time passes there, and
three ticks count you in when you go on.

## Settings and high scores

They are two JSON files. Each is written to a new file which then replaces the
old one. Values that make no sense are ignored when they are read.

`assets/help.html` is made from README.md and ACCESSIBILITY.md by
`make_help.py`.
