# PA2 Aux: your analysis (TODO 9)

Write in your own words, wherever it says *your answer*.

---

## Part 1 · The mix

### 1. How fast is it?

`n` is the number of songs in your library, and `T` is the trip's length in seconds. Give the Big-O, and one sentence of why: what does the code actually do?

| Function | Big-O | Why |
|---|---|---|
| `all_mixes`, in the worst case | *your answer* | *your answer* |
| `count_mixes`, with the memo | *your answer* | *your answer* |
| `smart_shuffle`, without `could_still_work` | *your answer* | *your answer* |

### 2. The memo race

Run `python3 race.py`, and paste your table here:

```
paste your table here
```

**a)** Each round adds 2 songs. About how many times longer does each round take with no memo, and why that number?

*your answer*

**b)** Why does the memo column barely change?

*your answer*

**c)** In the 8 minute walk, `4 + 3` and `5 + 2` both reach 7 minutes by the last song. Why can `count_mixes` reuse one answer for both, but `all_mixes` can't?

*your answer*

---

## Part 2 · The queue

### 3. How fast is it?

`m` is the number of songs up next, or of requests waiting in the Jam.

| Operation | Big-O | Why |
|---|---|---|
| `play_next` | *your answer* | *your answer* |
| `skip` | *your answer* | *your answer* |
| `up_next(5)` | *your answer* | *your answer* |
| `FairJam.next_request` | *your answer* | *your answer* |
| `play_next`, if `_up_next` were a plain Python list | *your answer* | *your answer* |

### 4. Jam night

Run `python3 app.py`, choose 8, and paste the table here:

```
paste your table here
```

**a)** With one line (FIFO), who waited longest for their first song, and why?

*your answer*

**b)** With take turns, who's better off, and who pays for it?

*your answer*

**c)** The longest wait got worse with take turns: 31:59 instead of 26:05. So why would a party app still choose it?

*your answer*

---

## Your music

Where did your songs come from (which playlist, which app)? How long is your real commute, and how many mixes fit it?

*your answer*
