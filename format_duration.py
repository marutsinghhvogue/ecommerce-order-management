"""Format a number of seconds as a short human-readable duration."""


def format_duration(seconds):
    """Return seconds as e.g. "1h 1m 1s", leaving out zero units.

    0 gives "0s". Fractions of a second are dropped. Negative values,
    booleans and non-numbers raise an error.
    """
    if isinstance(seconds, bool) or not isinstance(seconds, (int, float)):
        raise TypeError("seconds must be a number")
    if seconds != seconds or seconds in (float("inf"), float("-inf")):
        raise ValueError("seconds must be finite")
    if seconds < 0:
        raise ValueError("seconds must not be negative")

    total = int(seconds)
    hours, rest = divmod(total, 3600)
    minutes, secs = divmod(rest, 60)

    parts = []
    if hours:
        parts.append(f"{hours}h")
    if minutes:
        parts.append(f"{minutes}m")
    if secs or not parts:
        parts.append(f"{secs}s")
    return " ".join(parts)
