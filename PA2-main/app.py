"""
MCON 264 · Programming Assignment 2: Aux · app.py
==================================================
Your app! Run it:

    python3 app.py          (Windows:  py app.py)

    TODO 8   the two settings just below: make it yours

Everything else is written for you. Every screen calls the code you write in
mixes.py, player.py and jam.py.
"""

import math
import sys
import time

from jam import load_night, night_report
from mixes import fit_mixes, fit_window, how_many_mixes, mix_seconds, shuffle_mix
from player import PlayQueue
from songs import clock, load_library


# ==================================================================== TODO 8
# Make it yours. Put your own songs in data/my_library.csv (README: "Your
# music"), then change these two settings.

LIBRARY_NAME = "Sample library"
LIBRARY_FILE = "data/sample_library.csv"

NIGHT_FILE = "data/sample_night.csv"         # the Jam night: you can keep this one


# ============================================================================
# Written for you: the screens.
# ============================================================================

def library_screen(library):
    print(f"\n  {LIBRARY_NAME.upper()} · {len(library)} songs · {clock(mix_seconds(library))}")
    for number, song in enumerate(library, start=1):
        print(f"  {number:>3}  {song}")


def quick_enough(library, high, limit=2_000_000):
    """all_mixes looks at every mix that isn't too long yet. At most `most`
    songs fit in high seconds, so this bounds how many calls that can take."""
    most, total = 0, 0
    for seconds in sorted(song.seconds for song in library):
        if total + seconds > high:
            break
        total += seconds
        most += 1
    n = len(library)
    return 2 * sum(math.comb(n, k) for k in range(most + 1)) <= limit


def mix_screen(library, queue, minutes):
    low, high = fit_window(minutes)
    start = time.perf_counter()
    count = how_many_mixes(library, minutes)
    took = time.perf_counter() - start
    print(f"\n  {count:,} mixes fit a {minutes} minute trip ({clock(low)} to {clock(high)}).")
    print(f"  Counted with your memo in {took:.4f} seconds.")
    if count == 0:
        print("  Try a longer trip: none of your mixes land in that last minute.")
        return
    if not quick_enough(library, high):
        print("  That's too many to list them all. Try a shorter trip.")
        return
    mixes = fit_mixes(library, minutes)
    mixes.sort(key=lambda mix: (mix_seconds(mix), len(mix)), reverse=True)
    print("\n  The closest fits:")
    for mix in mixes[:3]:
        print(f"    {clock(mix_seconds(mix)):>5}   " + ", ".join(song.title for song in mix))
    order = shuffle_mix(mixes[0])
    if order is None:
        order = mixes[0]
        print("\n  The closest fit, as it is (too many songs by one artist to keep them apart):")
    else:
        print("\n  The closest fit, smart shuffled so no artist plays twice in a row:")
    for number, song in enumerate(order, start=1):
        print(f"  {number:>3}  {song}")
    queue.add_mix(order)
    print(f"\n  Added to your queue: {len(order)} songs.")
    if queue.now_playing is None:
        print(f"  Now playing: {queue.skip()}")


def now_playing_screen(queue):
    print(f"\n  NOW PLAYING   {queue.now_playing if queue.now_playing else 'nothing yet'}")
    upcoming = queue.up_next(5)
    if not upcoming:
        print("  Up next: nothing. Build a mix (2), or add a song (6).")
        return
    print("  UP NEXT")
    for number, song in enumerate(upcoming, start=1):
        print(f"  {number:>3}  {song}")
    if len(queue) > len(upcoming):
        print(f"       and {len(queue) - len(upcoming)} more")


def skip_screen(queue):
    try:
        song = queue.skip()
    except IndexError:                       # NothingQueuedError is an IndexError
        print("\n  Nothing up next. Build a mix (2), or add a song (6).")
    else:
        print(f"\n  Now playing: {song}")


def find_song(library, words):
    """The first song whose title has these words in it, in any capitals. None if none."""
    words = words.strip().lower()
    for song in library:
        if words and words in song.title.lower():
            return song
    return None


def add_screen(library, queue, words, front):
    song = find_song(library, words)
    if song is None:
        print(f"\n  No song called {words.strip()!r} in your library.")
        return
    if front:
        queue.play_next(song)
        print(f"\n  Playing next: {song}")
    else:
        queue.add_to_queue(song)
        print(f"\n  Added to the end of your queue: {song}")


def history_screen(queue):
    played = queue.recently_played()
    if not played:
        print("\n  Nothing played yet.")
        return
    print("\n  RECENTLY PLAYED, newest first")
    for song in played:
        print(f"       {song}")


def jam_screen():
    try:
        requests, problems = load_night(NIGHT_FILE)
    except FileNotFoundError:
        print(f"\n  Can't find {NIGHT_FILE}. Check the settings at the top of app.py.")
        return
    for problem in problems:
        print(f"  Skipped {problem}")
    if not requests:
        print("\n  No requests in that night.")
        return
    print()
    print(night_report(requests))


MENU = """
  1  Your library              5  Play next
  2  Build a trip mix          6  Add to queue
  3  Now playing and up next   7  Recently played
  4  Skip                      8  Jam night
                               0  Quit"""


def run(choice, library, queue):
    """Show the screen for one menu choice."""
    if choice == "1":
        library_screen(library)
    elif choice == "2":
        text = input("  How long is your trip, in minutes? ").strip()
        if not text.isdigit() or int(text) == 0:
            print(f"  {text!r} isn't a number of minutes.")
        else:
            mix_screen(library, queue, int(text))
    elif choice == "3":
        now_playing_screen(queue)
    elif choice == "4":
        skip_screen(queue)
    elif choice == "5":
        add_screen(library, queue, input("  Song title: "), front=True)
    elif choice == "6":
        add_screen(library, queue, input("  Song title: "), front=False)
    elif choice == "7":
        history_screen(queue)
    elif choice == "8":
        jam_screen()
    else:
        print(f"  {choice!r} isn't on the menu.")


def main():
    try:
        library, problems = load_library(LIBRARY_FILE)
    except FileNotFoundError as error:
        print(f"\n  Can't find {error.filename}. Check the settings at the top of app.py.\n")
        sys.exit(1)
    for problem in problems:
        print(f"  Skipped {problem}")
    queue = PlayQueue()
    print(f"\n  AUX · {LIBRARY_NAME} · {len(library)} songs")
    while True:
        print(MENU)
        choice = input("  Choose: ").strip()
        if choice == "0":
            print("\n  See you next trip.\n")
            return
        try:
            run(choice, library, queue)
        except NotImplementedError as error:       # a TODO that isn't written yet
            print(f"\n  Not written yet: {error}. Run check_pa2.py to see what's next.")


if __name__ == "__main__":
    main()
