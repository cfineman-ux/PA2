# Programming Assignment 2: Aux

**MCON 264 Data Structures I · Fall 2026**
**Assigned:** Wednesday, December 2 · **Due:** Wednesday, December 16

Whoever has the aux controls the vibe. This assignment hands it to you.

You'll build **Aux**, a small music app in the spirit of Spotify, running on **your own songs**. It answers two real questions. Before you leave: which of my songs make a mix that ends right as I arrive? On the way: how does the queue work, and when friends share it, how do you keep it fair?

One app, two parts:

- **Part 1 · The mix** is Recursion II (Module 8): backtracking to build every mix that fits your trip, a memo to count them in a blink, and a smart shuffle that never plays the same artist twice in a row.
- **Part 2 · The queue** is Queues (Module 9): the mix from Part 1 becomes your queue, with Play next, Add to queue, Skip and Recently played. Then it becomes a Jam, a queue the whole group shares, where everyone takes turns.

There are 9 TODOs, and most are under ten lines.

---

## What you're building

Here's the finished app, on a made up library that comes with the assignment:

```
  AUX · Sample library · 16 songs

  1  Your library              5  Play next
  2  Build a trip mix          6  Add to queue
  3  Now playing and up next   7  Recently played
  4  Skip                      8  Jam night
                               0  Quit
  Choose: 2
  How long is your trip, in minutes? 12

  318 mixes fit a 12 minute trip (11:00 to 12:00).
  Counted with your memo in 0.0006 seconds.

  The closest fits:
    12:00   Late Train Home, Rooftop Static, Uptown Again, Low Battery
    12:00   Yellow Cab Heart, Rooftop Static, Low Battery, Ferris Wheel
    12:00   Yellow Cab Heart, Rooftop Static, Night Shift, Last Stop

  The closest fit, smart shuffled so no artist plays twice in a row:
    1  Rooftop Static · Static Bloom (3:30)
    2  Late Train Home · Neon Harbor (3:12)
    3  Low Battery · Kairo (2:22)
    4  Uptown Again · Neon Harbor (2:56)

  Added to your queue: 4 songs.
  Now playing: Rooftop Static · Static Bloom (3:30)

  Choose: 5
  Song title: golden

  Playing next: Golden Hour · Mira Moon (4:12)

  Choose: 4

  Now playing: Golden Hour · Mira Moon (4:12)

  Choose: 8

  JAM NIGHT · 11 songs added by Maya, Leo, Ari, Sam

            one line (FIFO)                take turns (fair)
              first   average   longest      first   average   longest
  Maya         0:00      9:36     18:50       0:00     17:03     31:59
  Leo         21:40     21:40     21:40       6:47      8:39     10:31
  Ari         23:32     24:48     26:05       8:39     12:55     17:11
  Sam         22:25     22:25     22:25       8:11      8:11      8:11
  everyone    16:54     15:44     26:05       5:54     13:58     31:59
```

(The menu prints before every `Choose:`; it's left out here to save space. Your shuffle will come out in a different order: it's random.)

Look at the Jam night. Maya added 6 songs right away, so with one plain line, Leo waited almost 22 minutes for his first song. When everyone takes turns, he waits under 7. You'll build both, and decide which one a party app should use.

---

## What it practices

| Part          | You build                                   | From class                                                                                                   |
| ------------- | ------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| 1 · The mix   | `all_mixes`, `count_mixes`, `smart_shuffle` | Module 8, Idea 1: backtracking (choose, explore, unchoose) and pruning. Module 8, Idea 2: memoization        |
| 2 · The queue | `PlayQueue`, `FairJam`, `jam_night`         | Module 9: first in, first out, the deque at both ends, hot potato's take turns, and the boba shop simulation |

---

## The files

| File                                               | What it is                                    | You edit it?                  |
| -------------------------------------------------- | --------------------------------------------- | ----------------------------- |
| `mixes.py`                                         | Part 1: the mix                               | **Yes:** TODOs 1 to 3         |
| `player.py`                                        | Part 2: now playing, up next, recently played | **Yes:** TODOs 4 and 5        |
| `jam.py`                                           | Part 2: the Jam                               | **Yes:** TODOs 6 and 7        |
| `app.py`                                           | the app: menu and screens                     | **Yes:** TODO 8, two settings |
| `data/my_library.csv`                              | your songs (just a header for now)            | **Yes:** TODO 8               |
| `analysis.md`                                      | your written answers                          | **Yes:** TODO 9               |
| `songs.py`                                         | songs, and reading the CSV files              | No, but read it               |
| `check_pa2.py`                                     | the checker                                   | No                            |
| `race.py`                                          | the memo race                                 | No                            |
| `data/sample_library.csv`, `data/sample_night.csv` | a made up library, and a made up Jam night    | No                            |

---

## Getting started

1. Unzip the folder and open it in VS Code.
2. Open a terminal there and run the checker, before you write anything:

```
python3 check_pa2.py          (Windows:  py check_pa2.py)
```

```
MCON 264 PA2 Aux: checking your code

[TODO] TODO 1  all_mixes
       not written yet: TODO 1: write all_mixes
       hint: Prune first (total > high: return). Base case: i == len(songs): save list(chosen) if total >= low, then return. ...
[TODO] TODO 2  count_mixes
   ...
0 of 8 done. TODO 9 is your written analysis.md.
Next up: TODO 1
```

Every TODO you finish flips one line to `[DONE]`. Run the checker after every TODO, and read its hint whenever you're stuck. You can also run `python3 app.py` at any time: a screen that needs a TODO you haven't written yet just says so.

---

## The plan

| When                      | Do this                                  | Checker says |
| ------------------------- | ---------------------------------------- | ------------ |
| This week, first          | Collect your songs (next section)        |              |
| By Wednesday, December 9  | Part 1: TODOs 1 to 3                     | 3 of 8       |
| By Wednesday, December 16 | Part 2: TODOs 4 to 7, then TODOs 8 and 9 | 8 of 8       |

---

## Your music

Start this on day one: it's quick, and it makes the whole app yours. You need **at least 15 songs** from your own playlists, by **at least 4 different artists**. Put in a few songs by the same artist too, or the smart shuffle has nothing to do.

For each song, you need the title, the artist, and its length. On a computer, Spotify and Apple Music show each song's length in a column next to the title. On a phone, play the song and read the time at the end of the progress bar.

Open `data/my_library.csv`. Keep the header line, then add one line per song, in exactly this format:

```
title,artist,length
Late Train Home,Neon Harbor,3:12
"Express, Not Local",Kairo,2:39
```

- **The length is minutes:seconds, with two digits of seconds:** `3:12`, `4:05`, `10:30`. Never `3.12` or `3:5`.
- **A title with a comma in it goes in double quotes**, like `"Express, Not Local"` above.
- **Same spelling every time:** `Neon Harbor` and `neon harbor ` look like one artist to you, but not to an `==`.

---

# Part 1 · The mix (`mixes.py`)

Your trip is 12 minutes. A mix **fits** when it ends in the trip's last minute: never longer than the trip, and at most 60 seconds short. So a 12 minute trip takes any mix from 11:00 to 12:00 long. `fit_window(12)`, written for you, gives you those two numbers in seconds: `(660, 720)`, called `low` and `high` below.

A mix is some of your songs, kept in library order. For every song, you make one choice: in the mix, or not. You've seen exactly that before.

### TODO 1 · `all_mixes`: every mix that fits

This is Module 8's `all_orders` with toppings (add it, or skip it), plus the pruning from the 8 minute walk to class:

```python
def all_mixes(songs, i, chosen, total, low, high, mixes):
```

- `i` is the song you're deciding about right now. `chosen` is the mix so far, the cup you fill and empty. `total` is how long `chosen` is, in seconds. Every mix that fits gets saved in `mixes`.
- **Prune:** if `total > high`, return right away. Adding more songs can't make a mix shorter.
- **Base case:** `i == len(songs)` means every song is decided. If `total >= low`, save a **copy**, `list(chosen)`, then return.
- **Choose, explore, unchoose:** add `songs[i]` to `chosen` and explore with it (`i + 1`, and `total` plus its seconds). Pop it back out and explore without it (`i + 1`, the same `total`).

The 8 minute walk from Module 8 (songs of 4, 3, 5, 2 and 1 minutes): with `low` and `high` both 480, you get the slide's three mixes, `4 3 1`, `3 5` and `5 2 1`. With the real window for an 8 minute trip, 420 to 480, you get six: those three, plus `4 3`, `4 2 1` and `5 2`, which end in the last minute.

### TODO 2 · `count_mixes`: how many fit, without building one

The app tells you how many mixes fit before it shows any. Counting by building them all is the slow way:

```python
def count_mixes(songs, i, total, low, high, memo):
```

Same choices as `all_mixes`, but every call returns a number: 0 when it's too long already, 1 or 0 at the base case, and otherwise the count **with** `songs[i]` plus the count **without** it.

Plain recursion makes about 2 \*\* n calls for n songs, and it keeps asking the same question. In the walk, `4 + 3` and `5 + 2` both reach 7 minutes by the last song, so the question `(i, total) = (4, 420)` gets asked twice: from `songs[4]` on, with 420 seconds so far, how many fit? The answer doesn't depend on which songs got you there. So pin it:

- the key is the pair `(i, total)`
- **check the pin first:** if the key is in `memo`, return `memo[key]`
- **pin before you return:** `memo[key] = ...`, then return it

**Why not `@cache`?** `songs` is a list, and a list can't be a dictionary key (`unhashable type`), so `@cache` can't take it. The memo is a dictionary you pass along yourself, like `fib(n, memo)`.

### TODO 3 · `smart_shuffle`: no artist twice in a row

A truly random shuffle often plays the same artist twice in a row, and listeners think it's broken. So music apps shuffle on purpose. Yours puts a mix in an order where no artist plays twice in a row:

```python
def smart_shuffle(mix, chosen, used):
```

This one returns the **first** order it finds, as a new list, or `None` if no order can work. It's the maze from Module 8: walk forward one choice at a time, and at a dead end, back up to the last fork and try the next way. The first time you reach the exit, stop and pass the answer back up.

- `used[k]` is `True` when `mix[k]` is already in `chosen`.
- **Base case:** every song placed? Return `list(chosen)`.
- Loop over every `k`. Skip a song that's used, or that has the same artist as the last song in `chosen`.
- **Choose** it (`used[k] = True`, append it). **Explore** only if `could_still_work(mix, used, its artist)`; if what comes back isn't `None`, return it: that's the exit. **Unchoose** it (pop, and `used[k] = False`).
- Tried everything? Return `None`: dead end, back up.

`could_still_work` is written for you, and it's the prune. It answers one question: with the songs that are left, is there still any order that works? Say 3 songs by one artist are left, and just 1 other song: no order can keep them apart. Without that check, a mix of 13 songs, 7 by one artist, takes over 3 million calls. With it, 14.

```
A1 A2 B1 C1     (A1 and A2 are by the same artist)   ->  [A1, B1, A2, C1]
A1 A2 A3 B1                                          ->  None
```

**The checker should now say 3 of 8. That's Part 1!** Run `python3 app.py`, choose 2, and build a mix.

---

# Part 2 · The queue (`player.py`, `jam.py`)

Your mix from Part 1 goes into a queue: first in, first out. But a music app needs both ends. "Play next" cuts to the front, and "Add to queue" goes to the back. That's a deque.

### TODO 4 · `add_to_queue`, `play_next`, `add_mix`, `up_next`

`PlayQueue` keeps the songs up next in `self._up_next`, a deque whose **front** (left end) plays next.

| Method               | What it does                                                   | Deque move                |
| -------------------- | -------------------------------------------------------------- | ------------------------- |
| `add_to_queue(song)` | the song goes to the back                                      | `append`                  |
| `play_next(song)`    | the song goes to the front, ahead of everything                | `appendleft`              |
| `add_mix(mix)`       | every song of the mix goes to the back, in order               | `append`, in a loop       |
| `up_next(n)`         | the next `n` songs, front first, as a list. It removes nothing | `list(...)`, then a slice |

A deque can't be sliced, but a list can: `list(self._up_next)` makes one.

### TODO 5 · `NothingQueuedError`, `skip`, `recently_played`

- **5a:** write `NothingQueuedError`, a two line class whose parent is `IndexError`: skipping with nothing up next is like `popleft` on an empty deque.
- **5b, `skip`:** nothing up next? Raise `NothingQueuedError("nothing up next")`, and change nothing: the song playing now keeps playing. Otherwise, the song playing now (if any) goes into `self._history`, and the front of `_up_next` comes off and becomes `now_playing`. Return it.
- **5c, `recently_played`:** the songs in `_history`, **newest** first, as a list.

`_history` is a `deque(maxlen=5)`, like `recent` in Module 9's deque demo: once it holds 5 songs, appending one more drops the oldest off the other end, by itself. That's why Recently played never grows past 5.

### TODO 6 · `FairJam`: everyone takes turns

A Jam is one queue the whole group shares, like a Spotify Jam at a party. `FifoJam`, written for you, is one plain line. It's simple, and it has a problem: add 6 songs in a row, and everyone else waits for all 6.

`FairJam` gives every friend their own line, and the friends themselves wait in a line for their turn. A queue of queues:

```
  Maya adds 3 songs, then Leo adds 1, then Ari adds 1:

  _waiting   {"Maya": [M1, M2, M3],  "Leo": [L1],  "Ari": [A1]}
  _turns     [Maya, Leo, Ari]

  plays      M1, L1, A1, M2, M3
```

- **6a, `add`:** the request joins the back of its friend's own deque (make one the first time). If that friend had nothing waiting, they join the back of `_turns` too. Add 1 to `_size`.
- **6b, `next_request`:** this is hot potato. `popleft` the friend at the front of `_turns`, and `popleft` their oldest request. If they still have songs waiting, append them to the back of `_turns` for their next turn. Take 1 off `_size`, and return the request. Nothing waiting at all? Raise `IndexError("the Jam is empty")`.

One promise keeps it working: **a friend is in `_turns` exactly when their own deque has songs in it.**

### TODO 7 · `jam_night`: the night, second by second

This is the boba shop simulation from Module 9, with songs instead of drinks:

| The boba shop                             | The Jam                                      |
| ----------------------------------------- | -------------------------------------------- |
| a customer walks in                       | a friend adds a song: `jam.add(request)`     |
| the barista serves the front of the line  | the next song starts: `jam.next_request()`   |
| each drink takes 3 minutes                | each song takes `request.song.seconds`       |
| wait = minute served minus minute arrived | wait = second started minus `request.second` |

The loop has the same three steps, once per second: every request whose second has come goes into the jam; if nothing is playing (`free_at <= second`) and the jam isn't empty, the next song starts; the clock ticks. Return a list of `(request, wait)` pairs, in the order the songs played.

`jam_night` doesn't care which jam it gets: anything with `add`, `next_request` and `len` works. That's how the app runs the same night through a `FifoJam` and a `FairJam`, and compares them.

**The checker should now say 7 of 8.** Run `python3 app.py` and try every option.

---

# Make it yours, and write it up

### TODO 8 · Your music

1. Fill `data/my_library.csv` with your songs (see "Your music" above).
2. Change the two settings at the top of `app.py`:

```python
LIBRARY_NAME = "Sarah's commute"
LIBRARY_FILE = "data/my_library.csv"
```

3. Run `python3 app.py`. If a line in your file has a mistake, the app tells you which line and why. Fix it and run again. Then build a mix for your real commute.

### TODO 9 · `analysis.md`

1. **How fast is each one?** Fill in the two Big-O tables, with one sentence of why for each row.
2. **The memo race.** Run `python3 race.py`. It counts mixes for bigger and bigger libraries, with your memo and with a memo that forgets everything (so it's plain recursion). Same function, same answers. Here's one real run:

```
  THE MEMO RACE: count every mix that fits a trip half as long as the library

  songs    trip   mixes that fit     no memo      x       memo      x
     12   19:00              268      0.001s  start    0.0009s  start
     14   22:00            1,018      0.005s   3.8x    0.0015s   1.6x
     16   25:00            3,842      0.021s   3.9x    0.0027s   1.8x
     18   29:00           14,714      0.091s   4.3x    0.0063s   2.3x
     20   32:00           56,151      0.329s   3.6x    0.0073s   1.2x
     22   35:00          216,059      1.437s   4.4x    0.0103s   1.4x
     24   38:00          835,693      3.752s   2.6x    0.0150s   1.5x
```

Your seconds will differ. Read the x columns. Paste your table into `analysis.md`, and answer the questions. 3. **Jam night.** Run `python3 app.py`, choose 8, paste the table, and answer the questions. 4. **Your music:** where your songs came from, and how many mixes fit your real commute.

**Done: the checker says 8 of 8, and `analysis.md` is filled in.**

---

## When something goes wrong

| What you see                                                           | What to do                                                                            |
| ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| `NotImplementedError: TODO 2: write count_mixes`                       | Delete that TODO's `raise` line before you write your code.                           |
| `Every mix came back empty`                                            | You saved `chosen` itself. Save a copy: `mixes.append(list(chosen))`.                 |
| `chosen after all_mixes is done ... expected: []`                      | A choose without its unchoose. Every `append` needs its `pop`.                        |
| `all_mixes made over 200,000 calls`                                    | Prune: return as soon as `total > high`.                                              |
| `count_mixes made over 500,000 calls`                                  | The memo isn't working: check `memo` first, and set `memo[key]` before you return.    |
| `count_mixes ... expected: 3, got: 4`                                  | The key has to be `(i, total)`, both of them.                                         |
| `smart_shuffle made over 100,000 calls`                                | Explore only when `could_still_work(...)` says so.                                    |
| `expected NothingQueuedError, got IndexError: pop from an empty deque` | Check for an empty `_up_next` before you `popleft`, and raise your own error.         |
| `next_request() raised IndexError, but len(jam) is still 2`            | After a friend's turn, if they still have songs, append them to the back of `_turns`. |
| `jam_night is still going long after the last song started`            | Every pending request needs `popleft`, and the clock needs `second += 1`.             |
| `Skipped line 5 of data/my_library.csv: ...`                           | That line has a mistake: the message says which. A comma inside a title needs quotes. |
| `Can't find data/my_library.csv`                                       | Check the settings at the top of `app.py`, and run from the assignment folder.        |

---

## Want more? (optional, just for fun)

Finished early? Keep a copy of your working version first, then try one:

- **Back button:** a `back()` method. The song playing now goes to the front of up next, and the newest song in `_history` plays again. (`_history` used from one end is a stack.)
- **Smarter Play next:** Play next can put two songs by the same artist back to back. Warn about it, or fix it.
- **Your own Jam night:** make `data/my_night.csv` with your friends' requests, and point `NIGHT_FILE` at it.
- **A gentler rule:** instead of strict turns, let a friend play up to 2 songs in a row. How do the waits change?

---

## How it's graded

| What                                                             | Points  |
| ---------------------------------------------------------------- | ------- |
| Part 1 · The mix: TODOs 1 to 3                                   | 35      |
| Part 2 · The queue: TODOs 4 to 7                                 | 35      |
| TODO 8 · Your music, and the app runs on it                      | 10      |
| TODO 9 · `analysis.md`: Part 1 questions 10, Part 2 questions 10 | 20      |
| **Total**                                                        | **100** |

---

## Done means

- [ ] `python3 check_pa2.py` says **8 of 8**.
- [ ] `python3 app.py` runs on **your** songs, and every menu option works.
- [ ] `analysis.md` is filled in.

---

## Submitting

Submit your whole zipped Aux folder by **Wednesday, December 16** on Canvas.

---

## Stuck?

1. Run the checker and read the hint for the first TODO that isn't done.
2. Read the docstring of the function you're writing: every one has an example.
3. For Part 1, trace the 8 minute walk on paper, like the topping tree. For Part 2, draw the deques as boxes.
4. Ask in the lab channel on Discord. Setup problems go in the debug channel.

Have fun with it, and pass the aux!
