"""
MCON 264 · Programming Assignment 2: Aux · the checker
=======================================================
Run it before you write anything, and again after every TODO:

    python3 check_pa2.py          (Windows:  py check_pa2.py)

It tries each TODO in order and prints [DONE] or [TODO] for each one. For the
FIRST one that isn't done, it shows what it tried, what it expected, what it
got, and a hint. TODO 9 is your written analysis.md, so it can't check that.

It also stops any recursion or loop that runs far longer than it should, so
the checker itself never gets stuck.

You don't edit this file. It's plain Python, nothing to install.
"""
import itertools
import os
import random
import threading
from collections import deque

import jam as J
import mixes as M
import player as P
from songs import Song, load_library

try:
    import app as A
except Exception as error:                     # a typo in app.py's settings
    A = None
    APP_PROBLEM = f"app.py can't load: {type(error).__name__}: {error}"
else:
    APP_PROBLEM = None


class Miss(Exception):
    """One check that didn't come out the way it should."""


class TooLong(BaseException):
    """Far more calls than the job needs. A BaseException, so `except Exception` can't hide it."""


def expect(what, got, wanted):
    if got != wanted:
        raise Miss(f"{what}\n       expected: {wanted}\n       got:      {got}")


def expect_raise(what, action, cls, mentions=None):
    """action() must raise cls (or a class under it)."""
    try:
        action()
    except NotImplementedError:
        raise
    except cls as error:
        message = str(error.args[0]) if error.args else ""
        if mentions is not None and mentions not in message:
            raise Miss(f"{what}\n       raised {cls.__name__}, good, but the message {message!r}\n"
                       f"       should mention {mentions!r}")
        return
    except Exception as error:
        raise Miss(f"{what}\n       expected {cls.__name__}, got {type(error).__name__}: {error}")
    raise Miss(f"{what}\n       expected {cls.__name__}, but nothing was raised")


def run_briefly(check, seconds=4):
    """Run one check in a thread, and give up after a few seconds."""
    outcome = {}

    def attempt():
        try:
            check()
        except BaseException as error:
            outcome["error"] = error

    worker = threading.Thread(target=attempt, daemon=True)
    worker.start()
    worker.join(seconds)
    if worker.is_alive():
        raise Miss(f"still running after {seconds} seconds: a recursion or a loop that never ends?")
    if "error" in outcome:
        raise outcome["error"]


def counted(module, name, limit, message):
    """Swap module.name for a copy that counts its calls, recursive calls included,
    and raises TooLong past limit. Returns (the counter, a function that puts it back)."""
    original = getattr(module, name)
    calls = [0]

    def wrapper(*args, **kwargs):
        calls[0] += 1
        if calls[0] > limit:
            raise TooLong(message)
        return original(*args, **kwargs)

    setattr(module, name, wrapper)
    return calls, lambda: setattr(module, name, original)


def guarded(module, name, limit, message, action):
    """Run action() with module.name counted. TooLong becomes a Miss with the message."""
    calls, restore = counted(module, name, limit, message)
    try:
        return action(), calls[0]
    except TooLong as error:
        raise Miss(str(error)) from None
    finally:
        restore()


def needs_app():
    if APP_PROBLEM:
        raise Miss(APP_PROBLEM)


# ---------------------------------------------------------------- test songs

def song(title, artist="Neon Harbor", seconds=180):
    return Song(title, artist, seconds)


def minutes_songs(*minutes):
    """Songs named by their length, like the 8 minute walk: 4, 3, 5, 2, 1."""
    return [song(f"{m} min song {k}", f"Artist {k}", m * 60) for k, m in enumerate(minutes)]


def short(mix):
    """A mix as the minutes of its songs, to read it easily: [4, 3, 1]."""
    return [s.seconds // 60 for s in mix]


def brute_force(songs, low, high):
    """Every mix that fits, found a completely different way: itertools."""
    found = []
    for size in range(len(songs) + 1):
        for combo in itertools.combinations(songs, size):
            if low <= sum(s.seconds for s in combo) <= high:
                found.append(list(combo))
    return found


def library_of(n, seed=264):
    rng = random.Random(seed)
    return [Song(f"Track {k + 1}", f"Artist {k % 7}", rng.randint(120, 270)) for k in range(n)]


def run_all_mixes(songs, low, high, chosen=None):
    mixes = []
    chosen = [] if chosen is None else chosen
    M.all_mixes(songs, 0, chosen, 0, low, high, mixes)
    return mixes


def same_mixes(what, got, wanted):
    """The same mixes, in any order. Each mix keeps the library's order."""
    def key(mixes):
        return sorted(tuple(s.title for s in mix) for mix in mixes)
    if any(not isinstance(mix, list) for mix in got):
        raise Miss(f"{what}\n       every saved mix should be a list of songs, got {got!r}")
    if key(got) != key(wanted):
        empties = got and all(len(mix) == 0 for mix in got)
        note = ("\n       Every mix came back empty: did you save chosen itself instead of a copy, list(chosen)?"
                if empties and any(len(mix) for mix in wanted) else "")
        raise Miss(f"{what}\n       expected {len(wanted)} mixes: {sorted(short(m) for m in wanted)}\n"
                   f"       got {len(got)} mixes:      {sorted(short(m) for m in got)}{note}")


def valid_order(mix, order):
    """order uses every song of mix once, and no artist plays twice in a row."""
    if not isinstance(order, list) or sorted(map(repr, order)) != sorted(map(repr, mix)):
        return False
    return all(order[k].artist != order[k + 1].artist for k in range(len(order) - 1))


# ---------------------------------------------------------------- Part 1

WALK = minutes_songs(4, 3, 5, 2, 1)          # Module 8's 8 minute walk


def todo_1():
    chosen = []
    got = run_all_mixes(WALK, 480, 480, chosen)
    same_mixes("all_mixes for the 8 minute walk (4, 3, 5, 2, 1 minutes), exactly 480 seconds", got,
               brute_force(WALK, 480, 480))
    expect("chosen after all_mixes is done: every choose needs its unchoose", chosen, [])
    for mix in got:
        positions = [WALK.index(s) for s in mix]
        if positions != sorted(positions):
            raise Miss(f"the mix {short(mix)} isn't in library order. Decide song i, then song i + 1, ...")
    same_mixes("all_mixes for the walk, 7:00 to 8:00 (420 to 480 seconds)",
               run_all_mixes(WALK, 420, 480), brute_force(WALK, 420, 480))
    same_mixes("all_mixes with nothing that fits: 30 to 50 seconds", run_all_mixes(WALK, 30, 50), [])
    lib = library_of(12)
    same_mixes("all_mixes for 12 songs, 10:00 to 11:00", run_all_mixes(lib, 600, 660), brute_force(lib, 600, 660))
    big = [song(f"Three minutes {k}", f"Artist {k}", 180) for k in range(26)]
    got, calls = guarded(M, "all_mixes", 200_000,
                         "all_mixes made over 200,000 calls for 26 songs and a 9 minute trip.\n"
                         "       Prune: return as soon as total > high. Adding songs can't make a mix shorter.",
                         lambda: run_all_mixes(big, 480, 540))
    expect("how many mixes of 26 three minute songs fit 8:00 to 9:00 (any 3 of them)", len(got), 2600)


def todo_2():
    def count(songs, low, high, memo=None):
        return M.count_mixes(songs, 0, 0, low, high, {} if memo is None else memo)
    expect("count_mixes for the 8 minute walk, exactly 480 seconds", count(WALK, 480, 480), 3)
    expect("count_mixes for the walk, 7:00 to 8:00", count(WALK, 420, 480), len(brute_force(WALK, 420, 480)))
    expect("count_mixes with nothing that fits", count(WALK, 30, 50), 0)
    lib = library_of(12)
    expect("count_mixes for 12 songs, 10:00 to 11:00", count(lib, 600, 660), len(brute_force(lib, 600, 660)))
    lib = library_of(16, seed=7)
    expect("count_mixes for 16 songs, 14:00 to 15:00", count(lib, 840, 900), len(brute_force(lib, 840, 900)))
    memo = {}
    big = library_of(40)
    got, calls = guarded(M, "count_mixes", 500_000,
                         "count_mixes made over 500,000 calls for 40 songs and a 20 minute trip.\n"
                         "       Is the memo working? Check the pin first: if (i, total) is in memo, return it.\n"
                         "       And pin before you return: memo[(i, total)] = the answer.",
                         lambda: count(big, 1140, 1200, memo))
    if not memo:
        raise Miss("count_mixes gave an answer, but it never pinned anything in memo.\n"
                   "       Before you return the count, save it: memo[(i, total)] = ...")
    expect("count_mixes for 40 songs, 19:00 to 20:00", got, 2_611_643)


def todo_3():
    a1, a2, a3 = song("A1", "Neon Harbor"), song("A2", "Neon Harbor"), song("A3", "Neon Harbor")
    b1, c1 = song("B1", "Kairo"), song("C1", "Lila Park")

    def shuffle(mix):
        before = list(mix)
        result = M.smart_shuffle(mix, [], [False] * len(mix))
        if mix != before:
            raise Miss("smart_shuffle changed the mix it was given. Build the order in chosen instead.")
        if result is mix:
            raise Miss("smart_shuffle gave back the mix itself. Return a new list: list(chosen).")
        return result

    got = shuffle([a1, a2, b1, c1])
    if not valid_order([a1, a2, b1, c1], got):
        raise Miss(f"smart_shuffle([A1, A2, B1, C1]), where A1 and A2 are by the same artist\n"
                   f"       expected an order with every song once and no artist twice in a row,\n"
                   f"       like [A1, B1, A2, C1]\n       got: {got}")
    expect("smart_shuffle([A1, A2, A3, B1]): three by one artist can't be kept apart",
           shuffle([a1, a2, a3, b1]), None)
    expect("smart_shuffle([]): nothing to order", shuffle([]), [])
    expect("smart_shuffle([B1]): one song", shuffle([b1]), [b1])
    mix = [song(f"Other {k}", f"Artist {k}") for k in range(5)] + [song(f"A{k}", "Neon Harbor") for k in range(6)]
    if not valid_order(mix, shuffle(mix)):
        raise Miss("smart_shuffle on 6 songs by one artist and 5 others should find an order\n"
                   "       (A, other, A, other, ...), but didn't")
    tight = [song(f"Other {k}", f"Artist {k}") for k in range(6)] + [song(f"A{k}", "Neon Harbor") for k in range(7)]
    got, calls = guarded(M, "smart_shuffle", 100_000,
                         "smart_shuffle made over 100,000 calls for 13 songs, 7 of them by one artist.\n"
                         "       Prune: after you choose, explore only if could_still_work(mix, used, that song's artist).",
                         lambda: shuffle(tight))
    if not valid_order(tight, got):
        raise Miss(f"smart_shuffle on 7 songs by one artist and 6 others: only A, other, A, ... works\n"
                   f"       got: {got}")
    hopeless = [song(f"A{k}", "Neon Harbor") for k in range(8)] + [song(f"Other {k}", f"Artist {k}") for k in range(5)]
    got, calls = guarded(M, "smart_shuffle", 100_000,
                         "smart_shuffle made over 100,000 calls on a mix that can't work at all.\n"
                         "       Prune: after you choose, explore only if could_still_work(mix, used, that song's artist).",
                         lambda: shuffle(hopeless))
    expect("smart_shuffle on 8 songs by one artist and 5 others: no order can work", got, None)


# ---------------------------------------------------------------- Part 2

def todo_4():
    a, b, c, d, x, y = (song(t) for t in "ABCDXY")
    q = P.PlayQueue()
    expect("up_next() on a new queue", q.up_next(), [])
    for s in (a, b, c):
        q.add_to_queue(s)
    expect("up_next() after add_to_queue A, B, C", q.up_next(), [a, b, c])
    expect("len(queue) after three songs", len(q), 3)
    q.play_next(d)
    expect("up_next(2) after play_next(D)", q.up_next(2), [d, a])
    expect("len(queue) after up_next: up_next only looks", len(q), 4)
    q.add_mix([x, y])
    expect("up_next(10) after add_mix([X, Y])", q.up_next(10), [d, a, b, c, x, y])
    expect("up_next(0)", q.up_next(0), [])
    if not isinstance(q._up_next, deque):
        raise Miss("_up_next should still be a deque: appendleft is O(1) on a deque, and O(n) on a list")


def todo_5():
    cls = getattr(P, "NothingQueuedError", None)
    if cls is None:
        raise Miss("NothingQueuedError isn't in player.py yet")
    if not (isinstance(cls, type) and issubclass(cls, IndexError)):
        raise Miss("NothingQueuedError should inherit from IndexError")
    songs = [song(t) for t in ("A", "B", "C", "D", "E")]
    q = P.PlayQueue(history_size=3)
    expect_raise("skip() on a new, empty queue", q.skip, cls)
    expect("now_playing after that failed skip", q.now_playing, None)
    q.add_mix(songs)
    expect("skip() with A, B, C, D, E up next", q.skip(), songs[0])
    expect("now_playing after that skip", q.now_playing, songs[0])
    expect("recently_played() while the first song plays", q.recently_played(), [])
    for k in range(1, 5):
        expect(f"skip() number {k + 1}", q.skip(), songs[k])
    expect("recently_played() after A, B, C, D played, with history_size=3: newest first, last 3 only",
           q.recently_played(), [songs[3], songs[2], songs[1]])
    expect_raise("skip() with nothing left up next", q.skip, cls)
    expect("now_playing after that failed skip: E keeps playing", q.now_playing, songs[4])
    expect("recently_played() after that failed skip: nothing changes", q.recently_played(),
           [songs[3], songs[2], songs[1]])


def request(second, friend, title, seconds=180):
    return J.Request(second, friend, song(title, f"{friend}'s artist", seconds))


def drain(jam):
    """Every request still waiting, in the order the jam plays them."""
    titles = []
    while len(jam) > 0:
        try:
            titles.append(jam.next_request().song.title)
        except IndexError:
            raise Miss(f"next_request() raised IndexError, but len(jam) is still {len(jam)}.\n"
                       "       A friend with songs waiting fell out of _turns: after their turn, if they\n"
                       "       still have songs, append them to the back of _turns.") from None
    return titles


def todo_6():
    jam = J.FairJam()
    for r in (request(0, "Maya", "M1"), request(1, "Maya", "M2"), request(2, "Maya", "M3"),
              request(3, "Leo", "L1"), request(4, "Ari", "A1")):
        jam.add(r)
    expect("len(jam) after 5 adds", len(jam), 5)
    expect("_turns after Maya adds 3, then Leo 1, then Ari 1", list(jam._turns), ["Maya", "Leo", "Ari"])
    expect("the order a FairJam plays them", drain(jam), ["M1", "L1", "A1", "M2", "M3"])
    expect("len(jam) after playing them all", len(jam), 0)
    expect_raise("next_request() on an empty FairJam", jam.next_request, IndexError)
    jam.add(request(10, "Maya", "M4"))
    expect("next_request() after Maya adds M4", jam.next_request().song.title, "M4")
    jam.add(request(11, "Leo", "L2"))
    jam.add(request(12, "Maya", "M5"))
    expect("_turns after Leo adds L2, then Maya adds M5: Maya rejoins at the back", list(jam._turns), ["Leo", "Maya"])
    expect("the order after that", drain(jam), ["L2", "M5"])
    big = J.FairJam()
    for k in range(30_000):
        big.add(request(k, ("Maya", "Leo", "Ari")[k % 3] if k < 29_000 else "Sam", f"S{k}"))
    titles = drain(big)
    expect("30,000 requests: the first five, Sam taking his turn after Ari", titles[:5],
           ["S0", "S1", "S2", "S29000", "S3"])
    expect("30,000 requests: Sam's first song comes in the first turn after he joins", titles.index("S29000"), 3)


class NewestFirstJam:
    """A terrible jam, only for testing: it plays the NEWEST request first, like a stack."""

    def __init__(self):
        self._pile = []

    def __len__(self):
        return len(self._pile)

    def add(self, r):
        self._pile.append(r)

    def next_request(self):
        if not self._pile:
            raise IndexError("the Jam is empty")
        return self._pile.pop()


class CountingJam:
    """Wraps a jam, and stops a night that runs far longer than its songs."""

    def __init__(self, jam, limit=200_000):
        self.jam, self.limit, self.steps = jam, limit, 0

    def _step(self):
        self.steps += 1
        if self.steps > self.limit:
            raise TooLong("jam_night is still going long after the last song started.\n"
                          "       Does every pending request come off with popleft? Does the clock tick (second += 1)?")

    def __len__(self):
        self._step()
        return len(self.jam)

    def add(self, r):
        self._step()
        self.jam.add(r)

    def next_request(self):
        self._step()
        return self.jam.next_request()


def night(jam, requests):
    try:
        played = J.jam_night(CountingJam(jam), requests)
    except TooLong as error:
        raise Miss(str(error)) from None
    if not isinstance(played, list):
        raise Miss(f"jam_night should return a list of (request, wait) pairs, got {played!r}")
    return [(r.song.title, wait) for r, wait in played]


def todo_7():
    two = [request(0, "Maya", "M1", 180), request(30, "Leo", "L1", 200)]
    expect("jam_night(FifoJam(), Maya at 0:00 with a 3:00 song, Leo at 0:30)", night(J.FifoJam(), two),
           [("M1", 0), ("L1", 150)])
    expect("jam_night with no requests", night(J.FifoJam(), []), [])
    late = [request(300, "Maya", "M1", 180), request(1000, "Leo", "L1", 200)]
    expect("jam_night where Maya adds at 5:00 and Leo long after her song ends", night(J.FifoJam(), late),
           [("M1", 0), ("L1", 0)])
    same = [request(60, "Maya", "M1", 100), request(60, "Leo", "L1", 100), request(60, "Ari", "A1", 100)]
    expect("jam_night with three songs added at the same second", night(J.FifoJam(), same),
           [("M1", 0), ("L1", 100), ("A1", 200)])
    party = [request(0, "Maya", "M1", 200), request(5, "Maya", "M2", 200), request(10, "Maya", "M3", 200),
             request(20, "Leo", "L1", 200), request(30, "Ari", "A1", 200)]
    expect("jam_night(FifoJam(), Maya adds 3, then Leo and Ari add 1 each)", night(J.FifoJam(), party),
           [("M1", 0), ("M2", 195), ("M3", 390), ("L1", 580), ("A1", 770)])
    expect("jam_night(NewestFirstJam(), the same night): any jam with add, next_request and len works",
           night(NewestFirstJam(), party), [("M1", 0), ("A1", 170), ("L1", 380), ("M3", 590), ("M2", 795)])


# ---------------------------------------------------------------- your music

def todo_8():
    needs_app()
    if A.LIBRARY_NAME.strip() in ("", "Sample library"):
        raise Miss("app.py's LIBRARY_NAME is still the sample: name your library, like \"Sarah's commute\"")
    path = A.LIBRARY_FILE
    if "sample_" in path:
        raise Miss(f"app.py's LIBRARY_FILE still points at {path}: point it at data/my_library.csv")
    if not os.path.exists(path):
        raise Miss(f"app.py's LIBRARY_FILE is {path!r}, but there's no such file")
    songs, problems = load_library(path)
    if problems:
        raise Miss("some lines in your library don't load. Fix these:\n       " + "\n       ".join(problems))
    if len(songs) < 15:
        raise Miss(f"{path} has {len(songs)} songs: it needs at least 15")
    artists = {s.artist.lower() for s in songs}
    if len(artists) < 4:
        raise Miss(f"{path} has {len(artists)} different artists: it needs at least 4")


CHECKS = [
    ("TODO 1", "all_mixes", todo_1,
     "Prune first (total > high: return). Base case: i == len(songs): save list(chosen) if total >= low, then "
     "return. Then choose songs[i], explore, unchoose, explore without it."),
    ("TODO 2", "count_mixes", todo_2,
     "Same shape as all_mixes, but return numbers: 0 when too long, 1 or 0 at the base case. key = (i, total): "
     "check memo first, and set memo[key] before you return it."),
    ("TODO 3", "smart_shuffle", todo_3,
     "Base case: len(chosen) == len(mix): return list(chosen). Loop over k: skip used songs and the last "
     "artist. Choose, explore only if could_still_work(...), return what you found, unchoose. Then return None."),
    ("TODO 4", "add_to_queue, play_next, add_mix, up_next", todo_4,
     "append for the back, appendleft for the front. add_mix appends each song in order. up_next: "
     "list(self._up_next)[:n]."),
    ("TODO 5", "NothingQueuedError, skip, recently_played", todo_5,
     "class NothingQueuedError(IndexError) with a docstring. skip: raise it when _up_next is empty; otherwise "
     "the old now_playing goes into _history, and popleft becomes now_playing. recently_played: newest first."),
    ("TODO 6", "FairJam", todo_6,
     "add: a new friend gets a deque; a friend whose line is empty joins the back of _turns. next_request: "
     "popleft a friend, popleft their request, and send them to the back of _turns if they have more."),
    ("TODO 7", "jam_night", todo_7,
     "It's the boba shop loop: while pending or len(jam) > 0: add every pending request whose second has come; "
     "if len(jam) > 0 and free_at <= second, start the next song; second += 1."),
    ("TODO 8", "your music", todo_8,
     "Put 15 or more of your own songs in data/my_library.csv (4 or more artists), then change LIBRARY_NAME "
     "and LIBRARY_FILE at the top of app.py."),
]


def main():
    print("MCON 264 PA2 Aux: checking your code\n")
    done, next_up = 0, None
    for label, name, check, hint in CHECKS:
        try:
            run_briefly(check)
        except Miss as miss:
            problem = str(miss)
        except NotImplementedError as error:
            problem = f"not written yet: {error}"
        except RecursionError:
            problem = "crashed with RecursionError: a recursion that never reaches its base case?"
        except Exception as error:
            problem = f"crashed with {type(error).__name__}: {error}"
        else:
            print(f"[DONE] {label:<7} {name}")
            done += 1
            continue
        print(f"[TODO] {label:<7} {name}")
        if next_up is None:
            next_up = label
            print(f"       {problem}")
            print(f"       hint: {hint}")
    print(f"\n{done} of {len(CHECKS)} done. TODO 9 is your written analysis.md.")
    if next_up:
        print(f"Next up: {next_up}")
    else:
        print("Every check passes! Finish analysis.md, and you're done.")


if __name__ == "__main__":
    main()
