# Changelog

The version is in `main.py` and `pyproject.toml`, and a test checks that they
match.

## 1.2.0, 31 December 2026

- T now throws the ball, in the original game and in the new ones. P is hard
  to reach when the right hand is on the arrow keys. P still works too.
- In the new games, G throws to the top receiver, where T did that before. B
  still throws to the bottom one. T, G and B are all keys of the left index
  finger.
- Grave, the key above Tab, says the last message again. Backspace still does
  it too.
- In the new games, W tells the down, the yards to go and the place, in place
  of Y. F tells the routes, in place of L. The old keys still work, and in a
  game for two Y stays, as W moves the safety there.

## 1.1.0, 31 December 2026

- **Game controllers are now off until you turn them on.** If you play with a
  controller, turn on Game controllers in Settings. You need the keyboard for
  that once. While it is off, the game does not look for controllers at all.
- The game can look for a new version and install it. Choose Check for updates
  in the main menu. It looks by itself only if you turn that on in Settings.
- If the game stops with an error or does not answer any more, it writes a
  report. You can read it, save it, email it or delete it. Your name, your
  files and other personal information are not in it, and nothing is sent
  until you send it yourself.
- Inside LED Games, the game follows the Settings of LED Games, until you
  change a line in the game itself.
- A problem with a screen reader or a controller no longer ends the game. A
  controller that nobody used can be taken away without stopping the game, and
  one that vibrates too slowly is left alone.
- The game also starts when Windows lists no screen.

## 1.0.0, 30 December 2026

The first version. The automatic tests pass, but blind players have not tested
it yet, and their reports are very welcome.

- The handheld of 1978 with passes, kickoffs, punts and field goals
- Two bells tell you when a pass will be caught
- New games with three plays, four routes and two receivers
- You defend too, as the safety
- A two-minute drill, overtime and three kinds of practice
- One or two players
- Speech through JAWS, NVDA, other screen readers or Windows
- Practice, sound lessons and a sound quiz
- Open source under the MIT License
- Works with a game controller, in the menus and in the games. The part Game
  controller in the help tells what each button does, and so does Controller
  buttons in the Help menu.
- The controller vibrates with what happens in a game. Controller vibration,
  in Settings, turns that off.
