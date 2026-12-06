"""
MCON 264 · Programming Assignment 2: Aux · race.py
===================================================
The memo race. Run it once TODO 2 passes:

    python3 race.py          (Windows:  py race.py)

It counts the mixes that fit a trip, two ways, for bigger and bigger
libraries: your count_mixes as it is, and your count_mixes with a memo that
forgets everything (so it's plain recursion). Same function, same answers.
The only difference is the memo.

THIS FILE IS WRITTEN FOR YOU. Nothing to change here.
"""

import random
import sys
import time

from mixes import count_mixes
from songs import Song, clock


class ForgetfulMemo(dict):
    """A memo that never finds a pin: every lookup misses, so every answer is
    worked out again, like plain recursion. It keeps only the answer pinned
    last, so  memo[key] = ...  then  return memo[key]  still works."""

    def __setitem__(self, key, value):
        super().clear()
        super().__setitem__(key, value)

    def __contains__(self, key):
        return False

    def get(self, key, default=None):
        return default


def library_of(n):
    """n made up songs, 2:00 to 4:30 long. The same songs every run."""
    rng = random.Random(264)
    return [Song(f"Track {k + 1}", f"Artist {k % 7}", rng.randint(120, 270)) for k in range(n)]


def timed(songs, low, high, memo):
    start = time.perf_counter()
    count = count_mixes(songs, 0, 0, low, high, memo)
    return count, time.perf_counter() - start


def main():
    print("  THE MEMO RACE: count every mix that fits a trip half as long as the library\n")
    print(f"  {'songs':>5}  {'trip':>6}  {'mixes that fit':>15}  {'no memo':>10}  {'x':>5}  {'memo':>9}  {'x':>5}")
    last_plain = last_memo = None
    for n in range(12, 26, 2):
        songs = library_of(n)
        high = sum(song.seconds for song in songs) // 2 // 60 * 60
        low = high - 60
        count, memo_time = timed(songs, low, high, {})
        plain_count, plain_time = timed(songs, low, high, ForgetfulMemo())
        if plain_count != count:
            sys.exit(f"  The two counts disagree ({plain_count} and {count}): run the checker first.")
        grow_plain = f"{plain_time / last_plain:.1f}x" if last_plain else "start"
        grow_memo = f"{memo_time / last_memo:.1f}x" if last_memo else "start"
        print(f"  {n:>5}  {clock(high):>6}  {count:>15,}  {plain_time:>9.3f}s  {grow_plain:>5}"
              f"  {memo_time:>8.4f}s  {grow_memo:>5}")
        last_plain, last_memo = plain_time, memo_time
        if plain_time > 10:
            print("  (stopping here: the next round would take a few minutes without a memo)")
            break


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError:
        print("\n  The race needs your count_mixes: finish TODO 2 first. Run check_pa2.py to see what's next.")
