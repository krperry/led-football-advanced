# Testing

## Automatic tests

    uv run pytest

- `tests/test_classic.py`: the original
- `tests/test_game.py`: the new games
- `tests/test_keys.py`: random keys in every game, for one and two players
- `tests/test_shell.py`, `tests/test_menu.py` and
  `tests/test_sound_switches.py`: menus, settings, speech, stopping, high
  scores and missing sound devices

They use dummy sound and video devices, and also run on GitHub for every push.
The build script starts the compiled game with `--self-test`, which checks its
files, its sound device and its speech libraries.

## What the tests of this game cover

- Kickoffs, touchbacks, punts and field goals
- Running, the edge of the field, tackles, downs and safeties
- Passes that are caught, intercepted and incomplete, and that the two bells
  never lie
- The clock, the quarters and the second kickoff
- Routes, open receivers, the kick meter, overtime and the safety
- Whole games between two computer players
- The same game from small and large steps of time
- A pretended player who only hears the sounds and gains ground

## Tests that need a person

None of these had been done when version 1.0.0 was made.

- [ ] JAWS: every menu, a whole game, every question key
- [ ] NVDA: the same
- [ ] Windows speech with no screen reader running: the same
- [ ] A Monarch or another braille display
- [ ] Learn the sounds from scratch with ACCESSIBILITY.md
- [ ] A whole game in mono with one ear
- [ ] A whole game by keyboard with the screen off
- [ ] A blind and a sighted player taking turns
- [ ] Whether any sound is unpleasant, too loud or hides another
- [ ] Install, play and uninstall on a clean computer
- [ ] High contrast and full screen, by a player with low vision

## Known limits

- The delay from a key press to the sound was not measured.
- The installer is not signed.
- Linux and macOS have not been tried.
