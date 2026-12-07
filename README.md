# The Hundredth Floor — a four-line game pitch

[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/usahasampingan/pitch-jam/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/usahasampingan/pitch-jam/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

## The pitch

```
Name: The Hundredth Floor
Hook: A hungry elevator climbs 100 floors of 30-second chaos, and you have exactly one life to reach the roof — the only way out.
Core loop: Step out, survive the floor's trap or monster, grab one upgrade, ride up; die once and you restart in the lobby.
Why replay: No two rides share a floor order or upgrade combo, a run lasts five minutes, and every death hands you one floor's trick for the next ride.
```

81 words, 431 characters, exactly 4 lines.

## Why it replays

The pitch is built around the four things that make a game worth a
hundred runs: a run lasts five minutes, every run is a different sequence
of floors and upgrades, death is permanent but cheap, and each death
teaches the player one concrete trick. The elevator is the whole game
structure — one verb (ride up), one threat (the floor), one reward (the
upgrade) — so it is buildable as a small game: a set of 30-second
micro-challenges, a shuffled floor order, and a small upgrade pool.

## Run it

`main.py` validates the pitch against the competition gate (exactly 4
lines, at most 120 words, at most 800 characters, plain UTF-8 text) and
writes it to `/output/entry.txt`:

```sh
python3 entry/main.py
```
