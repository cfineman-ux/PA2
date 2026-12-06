"""
MCON 264 · Programming Assignment 2: Aux · songs.py
====================================================
Songs, and reading your library from a CSV file.

THIS FILE IS WRITTEN FOR YOU. Nothing to change here, but read it: every
other file uses Song and clock().
"""

import csv


class Song:
    """One song.

        title     "Late Train Home"
        artist    "Neon Harbor"
        seconds   192          (that's 3:12)

    Two songs are equal (==) when the title, the artist and the length all match.
    """

    def __init__(self, title, artist, seconds):
        self.title = title
        self.artist = artist
        self.seconds = seconds

    def __eq__(self, other):
        return isinstance(other, Song) and (self.title, self.artist, self.seconds) == \
            (other.title, other.artist, other.seconds)

    def __hash__(self):
        return hash((self.title, self.artist, self.seconds))

    def __repr__(self):
        return f"{self.title} · {self.artist} ({clock(self.seconds)})"


def clock(seconds):
    """Seconds as a clock: 192 is "3:12", and 3725 (over an hour) is "1:02:05"."""
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    if hours:
        return f"{hours}:{minutes:02}:{secs:02}"
    return f"{minutes}:{secs:02}"


def parse_clock(text):
    """"3:12" becomes 192, and "0:00" becomes 0. Anything else raises ValueError."""
    parts = text.strip().split(":")
    if len(parts) != 2 or not parts[0].isdigit() or not parts[1].isdigit() or len(parts[1]) != 2:
        raise ValueError(f"a length or a time should look like 3:12, got {text.strip()!r}")
    minutes, secs = int(parts[0]), int(parts[1])
    if secs > 59:
        raise ValueError(f"there are only 59 seconds in a minute, got {text.strip()!r}")
    return minutes * 60 + secs


def parse_song(fields):
    """One CSV row, like  Late Train Home,Neon Harbor,3:12  becomes one Song."""
    fields = [field.strip() for field in fields]
    if len(fields) != 3:
        raise ValueError(f"expected 3 values (title,artist,length), got {len(fields)}. "
                         f"A title with a comma in it goes in quotes")
    title, artist, length = fields
    if not title or not artist:
        raise ValueError("the title and the artist can't be blank")
    seconds = parse_clock(length)
    if seconds == 0:
        raise ValueError("a song can't be 0:00 long")
    return Song(title, artist, seconds)


def load_rows(path, parse):
    """Every row of a CSV file after the header, parsed. Returns (items, problems).

    A bad row is reported and skipped, so one typo never crashes the app.
    A missing file raises FileNotFoundError, and the app catches that.
    """
    items, problems = [], []
    with open(path, encoding="utf-8-sig", newline="") as file:
        for number, fields in enumerate(csv.reader(file), start=1):
            if number == 1 or not any(field.strip() for field in fields):
                continue
            try:
                item = parse(fields)
            except ValueError as error:            # a bad row: report it, skip it
                problems.append(f"line {number} of {path}: {error}")
            else:                                  # a good row: keep it
                items.append(item)
    return items, problems


def load_library(path):
    """Every song in a library file (title,artist,length). Returns (songs, problems)."""
    return load_rows(path, parse_song)
