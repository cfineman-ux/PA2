"""
MCON 264 · Programming Assignment 2: Aux · mixes.py
====================================================
Part 1: the mix. Recursion II: backtracking and memoization.

    TODO 1   all_mixes       every mix that fits your trip      choose, explore, unchoose, prune
    TODO 2   count_mixes     how many fit, without building one  a memo
    TODO 3   smart_shuffle   no artist twice in a row            backtrack until the first answer

Run the checker after every TODO:

    python3 check_pa2.py          (Windows:  py check_pa2.py)
"""

import random


# ============================================================================
# Written for you: small helpers that the TODOs and the app use.
# ============================================================================

def mix_seconds(mix):
    """How long a mix is, in seconds: every song's seconds, added up."""
    return sum(song.seconds for song in mix)


def fit_window(minutes):
    """A mix fits a trip when it ends in the trip's last minute: never longer
    than the trip, and at most 60 seconds short. Returns (low, high) in seconds.

        fit_window(12)   ->  (660, 720)       11:00 to 12:00
    """
    high = minutes * 60
    return high - 60, high


# ==================================================================== TODO 1
def all_mixes(songs, i, chosen, total, low, high, mixes):
    """TODO 1: save every mix that fits: low <= its length <= high, in seconds.

    A mix is some of the songs, in library order. For each song, from songs[i]
    on, you make one choice: in the mix, or not. That's all_orders from
    Module 8 (each topping: add it, or skip it), plus the pruning from the
    8 minute walk to class.

        songs       the whole library, a list of Song
        i           the song you're deciding about right now
        chosen      the mix so far: a list you fill and empty, like the topping cup
        total       how long chosen is, in seconds
        low, high   the window a mix has to land in
        mixes       where every mix that fits gets saved

    Called like this (fit_mixes, below, does it for you):

        mixes = []
        all_mixes(songs, 0, [], 0, low, high, mixes)

    The 8 minute walk from Module 8: songs of 4, 3, 5, 2 and 1 minutes, with
    low and high both 480 seconds (exactly 8 minutes), saves the slide's three
    mixes: 4 3 1, then 3 5, then 5 2 1.
    """
    # 1. Too long already (total > high)? Return right away: adding more songs
    #    can't make a mix shorter. That's the pruning.
    # 2. Base case: every song decided (i == len(songs)). If total >= low,
    #    save a COPY: mixes.append(list(chosen)). Then return.
    # 3. Choose songs[i], and explore with it: i + 1, and total plus its seconds.
    #    Unchoose it, and explore without it: i + 1, and the same total.
    #
    # TODO 1: delete the raise line below and write your code here.
    raise NotImplementedError("TODO 1: write all_mixes")


def fit_mixes(songs, minutes):
    """Every mix of songs that fits a trip of that many minutes. Uses your TODO 1."""
    low, high = fit_window(minutes)
    mixes = []
    all_mixes(songs, 0, [], 0, low, high, mixes)
    return mixes


# ==================================================================== TODO 2
def count_mixes(songs, i, total, low, high, memo):
    """TODO 2: HOW MANY mixes fit, without building a single one.

    The same choices as all_mixes, but every call returns a number:

        too long already          ->  0
        every song decided        ->  1 if total >= low, otherwise 0
        otherwise                 ->  the count WITH songs[i], plus the count WITHOUT it

    Plain recursion makes about 2 ** len(songs) calls, and it keeps asking the
    same question: "from song i on, with total seconds so far, how many fit?"
    So pin each answer in memo, a dictionary, under the key (i, total).
    Module 8, Idea 2: check the pin first, and pin before you return.

    Why not @cache? songs is a list, and a list can't be a dictionary key
    ("unhashable type"), so @cache can't take it. The memo is a dictionary you
    pass along yourself, like fib(n, memo).

    Called like this (how_many_mixes, below, does it for you):

        count_mixes(songs, 0, 0, low, high, {})

    The 8 minute walk again, exactly 480 seconds: 3. The same three mixes.
    """
    # 1. Too long already? Return 0.
    # 2. Every song decided? Return 1 if total >= low, otherwise 0.
    # 3. key = (i, total). Pinned already (key in memo)? Return memo[key].
    # 4. Work it out once: the count with songs[i] plus the count without it.
    #    Pin it in memo[key], then return it.
    #
    # TODO 2: delete the raise line below and write your code here.
    raise NotImplementedError("TODO 2: write count_mixes")


def how_many_mixes(songs, minutes):
    """How many mixes of songs fit a trip of that many minutes. Uses your TODO 2."""
    low, high = fit_window(minutes)
    return count_mixes(songs, 0, 0, low, high, {})


# ==================================================================== TODO 3
def could_still_work(mix, used, last_artist):
    """Written for you: the pruning test for TODO 3.

    True when the songs not used yet could still be put in an order with no
    artist twice in a row, right after a song by last_artist. False means the
    branch is a dead end already: say, 3 songs by one artist and only 1 other
    song left. It never says False for a branch that could still work.
    """
    left = {}
    for k in range(len(mix)):
        if not used[k]:
            artist = mix[k].artist
            left[artist] = left.get(artist, 0) + 1
    remaining = sum(left.values())
    for artist, count in left.items():
        # Some artist needs every other spot. Right after last_artist, their
        # own first spot is gone.
        room = remaining // 2 if artist == last_artist else (remaining + 1) // 2
        if count > room:
            return False
    return True


def smart_shuffle(mix, chosen, used):
    """TODO 3: an order for the mix where no artist plays twice in a row.

    Returns the FIRST order it finds, as a new list. If there's no such order
    at all, returns None.

        mix       the songs to put in order. Don't change it.
        chosen    the order so far: a list you fill and empty, like the topping cup
        used      a list of True or False: used[k] is True when mix[k] is in chosen

    Called like this (shuffle_mix, below, does it for you):

        smart_shuffle(mix, [], [False] * len(mix))

    This is the maze from Module 8: walk forward one choice at a time, and at a
    dead end, back up to the last fork and try the next way. The first time you
    reach the exit, with every song placed, stop and pass the answer back up.

        A1 A2 B1 C1     (A1 and A2 are by the same artist)
            ->  [A1, B1, A2, C1]: A2 can't follow A1, so B1 goes next
        A1 A2 A3 B1
            ->  None: three by A and one other song can never be kept apart
    """
    # 1. Base case: every song placed (len(chosen) == len(mix))?
    #    Return a copy: list(chosen).
    # 2. last = the artist of the last song in chosen, or None if chosen is empty.
    # 3. For each k in range(len(mix)):
    #        skip k if it's used already, or if mix[k].artist == last
    #        choose:    used[k] = True, and chosen.append(mix[k])
    #        prune:     explore only if could_still_work(mix, used, mix[k].artist)
    #        explore:   found = smart_shuffle(mix, chosen, used)
    #                   if found is not None, return found: that's the exit
    #        unchoose:  chosen.pop(), and used[k] = False
    # 4. Every way from here was a dead end: return None.
    #
    # TODO 3: delete the raise line below and write your code here.
    raise NotImplementedError("TODO 3: write smart_shuffle")


def shuffle_mix(mix, seed=None):
    """Shuffle the mix, then fix it with your TODO 3 so no artist plays twice
    in a row. Returns the new order, or None when no order can work."""
    order = list(mix)
    random.Random(seed).shuffle(order)
    return smart_shuffle(order, [], [False] * len(order))
