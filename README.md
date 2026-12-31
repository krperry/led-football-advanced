# LED Football Advanced

Football with passes, kicks and running back. The original game plays like
Mattel's Football 2 of 1978: ten yards of lights, three lanes, a receiver who
gets free, kickoffs, punts and field goals. Blind and sighted players play the
same game by the same rules, and you can play it entirely by ear.

In the extended games you choose the play, throw to one of two receivers who
run routes, and defend as the safety.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-football-advanced/releases/latest) and
run it. You do not need Python or an administrator password. The installer is
not signed, so Windows may warn about it. If there is no release yet, run it
from the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none. Stereo headphones are best, but one ear or
one speaker is enough.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays like Mattel's Football 2 of 1978. You have ten yards of the field
in front of you, with three lanes. Home runs to the right and Visitor to the
left. When you run off the end, the next ten yards come.

Every play begins with S or C. S tells the down, the yards to go and the
place. C tells the score and the time. Both bring the teams to the line. Then
any arrow starts the play. One press is one yard, or one lane.

Five defenders come for you. Three stand in front of you, one in each lane.
Lead them to one side, and run where the lane is clear. You may also run back.
You have four downs to go ten yards.

To pass, step back and wait. When the receiver is in your lane, and no
defender past the line is between you, press T. If a defender is there, he
takes the ball. If the receiver is in another lane, the pass is incomplete.
After the catch you run with the receiver.

K before the play starts is a punt. For a field goal, first step back two
yards, then press K. Its length is chance: from the 10 yard line it nearly
always goes in, and from the 45 almost never. If it misses, the other side
starts at its 20.

A touchdown is worth 7 points, a field goal 3, and a safety 2, when you are
caught behind your own goal line. There are four quarters of 15 minutes. Each
minute takes 10 seconds, and the clock runs only while the ball is in play.

For blind players: a beep is a defender in your lane, high when he is near.
Two short ones that go up or down are the lanes above and below. A low click
means that your lane is clear. A bell is the receiver: it bends up or down to
his lane. Two quick bells mean that a pass will be caught.

The original was made for two players who hand it over, and the machine always
defends. You can play like that, or let the computer play Visitor.

| Key | What it does |
|---|---|
| Arrows | Run one yard, or change the lane |
| T | Throw a pass |
| K | Kick off, punt, or kick a field goal |
| S | Status: down, yards to go and place. It also brings the teams to the line. |
| C | Score and time. It also brings the teams to the line. |
| Space or Enter | The next thing to do: line up, kick off, or pass |
| D | Where the defenders and the receiver are |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original game

Options:

- **Players:** 1, against the computer; 2, taking turns. At first 1. The
  original was made for two who hand it over.
- **Speed:** level 1, PRO 1; level 1, PRO 2; level 2, PRO 1; level 2, PRO 2.
  At first level 1, PRO 1. How often the defenders move.
- **Lanes to hear:** all three; only mine. At first all three.

### The extended games

- **Full game:** four quarters
- **Two-minute drill:** 45 seconds of play for one touchdown
- **Overtime:** in turn from 24 yards away, until one side is ahead

Options:

- **Players:** 1, against the computer; 2, taking turns. At first 1. The
  original was made for two who hand it over.
- **Computer players:** easy; regular; hard. At first regular.
- **Quarter:** 30 seconds, 1 minute or 2 minutes of play. At first 1 minute.
- **Practice:** Open receivers, Passing practice and Pass defense.

## How to play the extended games

In these games the field is 7 rows high, and you choose the play: 1 is a run,
2 a short pass, and 3 a long pass. Space snaps the ball. Hold the arrows to
run. Two arrows together run diagonally.

Two receivers run their routes, one from the top and one from the bottom. A
slant turns to the middle, and a hook stops after four steps. A streak goes
straight on, and a post turns to the middle far away. F tells you the routes
before the snap.

Each receiver has a sound: a bell for the top one, and two short notes for the
bottom one. Its height is the row. When a second, high note rings with it, he
is open. Tab changes the receiver, and Space or T throws to him. G and B throw
to the top and the bottom one at once.

The ball flies to the place where the receiver will be. Each defender beside
him may knock it down, or take it. You must throw from behind the line, and
not more than 40 yards. Don't wait too long: after two and a half seconds the
line breaks.

Buzzes are the defenders near you: a plain one is in your row, and one that
goes up or down is above or below you. Higher is nearer.

When the computer has the ball you are the safety, the last defender. Hold the
arrows to run to the one with the ball, and touch him. His sound comes from
his side, and bends up or down to his row. Beside a receiver you can break up
the pass.

K kicks: a field goal when you are near enough, or else a punt. Notes rise:
press K or Space at one with a bell in it. The meter has ten lights, and with
the tenth the kick goes wide.

You have four downs to go ten yards. A touchdown is worth 7, a field goal 3
and a safety 2. The clock runs only during plays.

Full game has four quarters. In the two-minute drill you have 45 seconds of
play for one touchdown from your 26 yard line. In overtime both sides start in
turn 24 yards from the goal, until one is ahead.

Two players: the one with the ball has the arrows. The other one is the
safety, with W, A, S and D.

| Key | What it does |
|---|---|
| 1, 2 and 3 | Choose a run, a short pass or a long pass |
| Space or Enter | Snap the ball, throw, or stop the kick |
| Arrows | Run. Hold them. |
| Tab | The other receiver |
| T | Throw to the receiver you chose |
| G and B | Throw to the top or bottom receiver |
| K | Kick, and stop the meter |
| W, A, S and D | Run as the safety, for two players |
| S | Score and time |
| W, or Y for two players | Down, yards to go and place |
| F | The receivers and their routes |
| D | Where the defenders are |
| C | Score and time, also for two players |

## Practice

Practice is in Options, when Game type is extended.

- **Open receivers:** ten passes without defenders
- **Passing practice:** ten passes against defenders
- **Pass defense:** stop ten passes as the safety

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Run one yard, or change the lane. |
| A | The next thing to do: line up, kick off, or pass. |
| B | Throw a pass. |
| X | Kick off, punt, or kick a field goal. |
| Y | Where the defenders and the receiver are. |
| Left bumper | Score and time. It also brings the teams to the line. |
| Right bumper | Status: down, yards to go and place. It also brings the teams to the line. |

### The new games

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Run. Hold them. |
| Left stick | It goes in eight directions. |
| A | Snap the ball, throw, or stop the kick. |
| B | Before the snap: choose a long pass. After it: pass. |
| X | Before the snap: choose a run. After it: the other receiver. |
| Y | Before the snap: choose a short pass. After it: where the defenders are. |
| Left bumper | Throw to the top receiver. |
| Right bumper | Throw to the bottom receiver. |
| Left trigger | The receivers and their routes. |
| Right trigger | Kick, and stop the meter. |
| Right stick, left and right | Choose a character. Press the stick to type it. Choose a run, a short pass or a long pass. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Throw to the receiver you chose; Score and time; Down, yards to go and place. |
| Second controller | With two people and two controllers, each has one side. The side that defends runs with the left stick or the directional pad. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in this folder:

    %APPDATA%\LED Football Advanced

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game, and three
ticks count you in when you go on.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDFootballAdvancedSetup-<version>.exe` with Inno Setup 6. If Inno
Setup is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `classic.py`: the original: ten columns, three lanes, passes, kicks and the
  clock
- `game.py`: the new games: plays, routes, coverage and the kick meter
- `handheld.py`: keys, words and sounds of the original
- `plays.py`: keys, words and sounds of the new games
- `fields.py`: held arrows, sides and the round of guiding sounds
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Football Advanced is open source under the [MIT License](LICENSE). It is
by Ken Perry and builds on [LED
Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Mattel, and contains no part
of its programs, manuals, recordings or artwork.
