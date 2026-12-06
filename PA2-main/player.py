"""
MCON 264 · Programming Assignment 2: Aux · player.py
=====================================================
Part 2: the queue. What's playing, what's up next, and what just played,
like Spotify's queue screen.

    TODO 4   add_to_queue, play_next, add_mix, up_next     a deque, used at both ends
    TODO 5   NothingQueuedError, skip, recently_played

Run the checker after every TODO:

    python3 check_pa2.py          (Windows:  py check_pa2.py)
"""

from collections import deque


# ==================================================================== TODO 5
#
# Write NothingQueuedError right here: a class line and a docstring. Its parent
# is IndexError: skipping with nothing up next is like popleft on an empty deque.


class PlayQueue:
    """The queue screen of a music app.

        now_playing   the song playing right now, or None before anything plays
        _up_next      a deque of songs. The FRONT (left end) plays next.
        _history      a deque of the songs that already played, oldest first.
                      maxlen keeps only the last few: once it's full, appending
                      one more drops the oldest off the other end. That's
                      Recently played.

    Written for you: __init__ and __len__.
    """

    def __init__(self, history_size=5):
        self.now_playing = None
        self._up_next = deque()
        self._history = deque(maxlen=history_size)

    def __len__(self):
        """len(queue): how many songs are up next."""
        return len(self._up_next)

    # ================================================================ TODO 4
    def add_to_queue(self, song):
        """TODO 4a: Add to queue. The song goes to the BACK, behind everything up next. O(1)."""
        # TODO 4a: delete the raise line below and write your code here.
        raise NotImplementedError("TODO 4a: write add_to_queue")

    def play_next(self, song):
        """TODO 4b: Play next. The song goes to the FRONT, ahead of everything up next. O(1)."""
        # TODO 4b: delete the raise line below and write your code here.
        raise NotImplementedError("TODO 4b: write play_next")

    def add_mix(self, mix):
        """TODO 4c: every song of mix goes to the back, in the mix's order.

        Up next is A, B, and the mix is X, Y, Z:  up next becomes A, B, X, Y, Z.
        """
        # TODO 4c: delete the raise line below and write your code here.
        raise NotImplementedError("TODO 4c: write add_mix")

    def up_next(self, n=5):
        """TODO 4d: the next n songs, front first, as a list. It removes nothing.

        Fewer than n songs up next? All of them. Nothing up next? []
        """
        # A deque can't be sliced, but list(self._up_next) can be.
        #
        # TODO 4d: delete the raise line below and write your code here.
        raise NotImplementedError("TODO 4d: write up_next")

    # ================================================================ TODO 5
    def skip(self):
        """TODO 5b: move on to the next song, and return it.

        Nothing up next? Raise NothingQueuedError("nothing up next"), and change
        nothing: the song playing now keeps playing.

        Otherwise:
            1. the song playing now, if there is one, goes into _history
            2. the front of _up_next comes off, and becomes now_playing
            3. return it
        """
        # TODO 5b: delete the raise line below and write your code here.
        raise NotImplementedError("TODO 5b: write skip")

    def recently_played(self):
        """TODO 5c: the songs in _history, NEWEST first, as a list.

        Played A, then B, then C:   [C, B, A]
        """
        # TODO 5c: delete the raise line below and write your code here.
        raise NotImplementedError("TODO 5c: write recently_played")
