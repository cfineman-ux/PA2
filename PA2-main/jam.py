"""
MCON 264 · Programming Assignment 2: Aux · jam.py
==================================================
Part 2, continued: the Jam. One queue that a whole group of friends shares,
like a Spotify Jam at a party or on a road trip.

    TODO 6   FairJam.add, FairJam.next_request    take turns: a queue of queues
    TODO 7   jam_night                             the whole night, second by second

Run the checker after every TODO:

    python3 check_pa2.py          (Windows:  py check_pa2.py)
"""

from collections import deque

from songs import clock, load_rows, parse_clock, parse_song


# ============================================================================
# Written for you: a request, and the plain Jam that FairJam has to beat.
# ============================================================================

class Request:
    """One friend adding one song to the Jam, at one moment of the night.

        second   when they added it: seconds since the night started
        friend   "Maya"
        song     a Song
    """

    def __init__(self, second, friend, song):
        self.second = second
        self.friend = friend
        self.song = song

    def __repr__(self):
        return f"{clock(self.second)} {self.friend}: {self.song}"


class FifoJam:
    """One shared line: first added, first played. A plain queue.

    It's simple, and it has a problem: add 6 songs in a row, and everyone
    else waits for all 6.
    """

    def __init__(self):
        self._line = deque()

    def __len__(self):
        return len(self._line)

    def add(self, request):
        self._line.append(request)

    def next_request(self):
        if not self._line:
            raise IndexError("the Jam is empty")
        return self._line.popleft()


# ==================================================================== TODO 6
class FairJam:
    """Everyone takes turns: Maya, Leo, Ari, Maya, Leo, Maya, ...

    Each friend has their own line, and the friends themselves wait in a line
    for their turn. A queue of queues:

        _waiting   a dictionary: each friend -> a deque of their requests, oldest first
        _turns     a deque of the friends who have songs waiting, in turn order
        _size      how many requests are waiting, in all

        Maya adds 3 songs, then Leo adds 1, then Ari adds 1:

            _waiting   {"Maya": [M1, M2, M3], "Leo": [L1], "Ari": [A1]}
            _turns     [Maya, Leo, Ari]
            plays      M1, L1, A1, M2, M3

    One promise keeps it working: a friend is in _turns exactly when their own
    line has songs in it.

    Written for you: __init__ and __len__.
    """

    def __init__(self):
        self._waiting = {}
        self._turns = deque()
        self._size = 0

    def __len__(self):
        """len(jam): how many requests are waiting, in all."""
        return self._size

    def add(self, request):
        """TODO 6a: the request joins the back of its friend's own line. O(1).

        If that friend had nothing waiting, they weren't in _turns, so they
        join the back of _turns too.
        """
        # friend = request.friend
        # 1. No line for this friend yet? Give them one: self._waiting[friend] = deque()
        # 2. Their line is empty right now? Then they're not in _turns:
        #    append them to the back of _turns.
        # 3. Append the request to their line, and add 1 to _size.
        #
        # TODO 6a: delete the raise line below and write your code here.
        raise NotImplementedError("TODO 6a: write FairJam.add")

    def next_request(self):
        """TODO 6b: whose turn is it? Take their oldest request, and return it. O(1).

        Nothing waiting at all? Raise IndexError("the Jam is empty").

        This is hot potato from Module 9: popleft the friend at the front of
        _turns, and popleft their oldest request. If they still have songs
        waiting, they go to the back of _turns for their next turn.
        """
        # TODO 6b: delete the raise line below and write your code here.
        raise NotImplementedError("TODO 6b: write FairJam.next_request")


# ==================================================================== TODO 7
def jam_night(jam, requests):
    """TODO 7: play a whole night of requests through a Jam, second by second.

        jam        an empty FifoJam or FairJam: anything with add, next_request and len
        requests   a list of Request, in time order

    Returns a list of (request, wait) pairs, in the order the songs played.
    wait is how long that song waited: the second it started, minus request.second.

    This is the boba shop from Module 9, with songs instead of drinks:

        boba shop                          the Jam
        a customer walks in                a friend adds a song: jam.add(request)
        the barista serves the front       the next song starts: jam.next_request()
        each drink takes 3 minutes         each song takes song.seconds
        wait = served minus arrived        wait = started minus request.second

    Two requests in a FifoJam: Maya adds a 3:00 song at 0:00, and Leo adds one
    at 0:30. Maya's starts at 0:00, so it waited 0. Leo's starts when Maya's
    ends, at 3:00, so it waited 180 - 30 = 150 seconds.
    """
    # pending = deque(requests)   the requests nobody has made yet, in time order
    # played = []                 (request, wait) pairs, in playing order
    # free_at = 0                 the second the song playing now ends
    # second = 0                  the clock
    #
    # While there are requests pending, or songs waiting in the jam (len(jam) > 0):
    #     1. Every pending request whose second has come (pending[0].second <= second)
    #        comes off the front of pending, and goes into the jam.
    #     2. If the jam has songs waiting and nothing is playing (free_at <= second),
    #        the next song starts: take jam.next_request(), save (request, wait),
    #        and set free_at to when it ends: second + request.song.seconds.
    #     3. Tick the clock: second += 1.
    # Return played.
    #
    # TODO 7: delete the raise line below and write your code here.
    raise NotImplementedError("TODO 7: write jam_night")


# ============================================================================
# Written for you: reading a night from a file, and the report.
# ============================================================================

def parse_request(fields):
    """One CSV row, like  0:30,Leo,Neon Sign,Kairo,3:05  becomes one Request."""
    fields = [field.strip() for field in fields]
    if len(fields) != 5:
        raise ValueError(f"expected 5 values (time,friend,title,artist,length), got {len(fields)}")
    time, friend, title, artist, length = fields
    if not friend:
        raise ValueError("the friend's name can't be blank")
    return Request(parse_clock(time), friend, parse_song([title, artist, length]))


def load_night(path):
    """Every request in a night file, in time order. Returns (requests, problems)."""
    requests, problems = load_rows(path, parse_request)
    requests.sort(key=lambda request: request.second)
    return requests, problems


def waits_by_friend(played):
    """{friend: [wait, wait, ...]}, from jam_night's (request, wait) pairs."""
    waits = {}
    for request, wait in played:
        waits.setdefault(request.friend, []).append(wait)
    return waits


def night_report(requests):
    """Run the same night through a FifoJam and a FairJam, and compare the waits:
    each friend's first song, their average, and their longest."""
    fifo = waits_by_friend(jam_night(FifoJam(), requests))
    fair = waits_by_friend(jam_night(FairJam(), requests))
    friends = []
    for request in requests:                       # in the order they first added a song
        if request.friend not in friends:
            friends.append(request.friend)

    def three(waits):
        return f"{clock(waits[0]):>7}{clock(round(sum(waits) / len(waits))):>10}{clock(max(waits)):>10}"

    lines = [f"  JAM NIGHT · {len(requests)} songs added by {', '.join(friends)}", "",
             f"  {'':<10}{'one line (FIFO)':<31}take turns (fair)",
             f"  {'':<10}{'first':>7}{'average':>10}{'longest':>10}    {'first':>7}{'average':>10}{'longest':>10}"]
    for name in friends:
        lines.append(f"  {name:<10}{three(fifo[name])}    {three(fair[name])}")

    def everyone(table):
        firsts = [table[name][0] for name in friends]
        waits = [wait for name in friends for wait in table[name]]
        return (f"{clock(round(sum(firsts) / len(firsts))):>7}{clock(round(sum(waits) / len(waits))):>10}"
                f"{clock(max(waits)):>10}")

    lines.append(f"  {'everyone':<10}{everyone(fifo)}    {everyone(fair)}")
    return "\n".join(lines)
