import datetime
import re


def _day(value):
    if not isinstance(value, str) or re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value) is None:
        raise ValueError("expected YYYY-MM-DD")
    return datetime.date.fromisoformat(value).toordinal()


def perform(request):
    if not isinstance(request, dict) or set(request) != {"dates", "as_of"}:
        raise ValueError("expected dates and as_of")
    dates = request["dates"]
    if not isinstance(dates, list) or len(dates) > 365:
        raise ValueError("invalid dates list")
    as_of = _day(request["as_of"])
    days = sorted({_day(value) for value in dates})
    if days and days[-1] > as_of:
        raise ValueError("future date")
    longest = 0
    run = 0
    previous = None
    for day in days:
        run = run + 1 if previous is not None and day == previous + 1 else 1
        longest = max(longest, run)
        previous = day
    return {"current": run if previous == as_of else 0, "longest": longest}
