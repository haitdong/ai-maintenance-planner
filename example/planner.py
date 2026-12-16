"""Find two consecutive maintenance days. Python 3.10+, synthetic data only."""

from dataclasses import dataclass
from datetime import date, timedelta
from typing import Literal, Mapping

Coverage = Literal["current", "stale", "missing"]


@dataclass(frozen=True)
class Day:
    coverage: Coverage
    activities: tuple[str, ...] = ()


@dataclass(frozen=True)
class Window:
    start: date
    end: date
    conflicts: tuple[str, ...]
    unverified: tuple[str, ...]

    @property
    def status(self) -> str:
        if self.conflicts:
            return "Conflict"
        return "Unverified" if self.unverified else "Eligible"


def check_windows(calendar: Mapping[date, Day], start: date, end: date) -> list[Window]:
    """Check an inclusive date range for one tool. Missing days stay unknown."""
    if end < start:
        raise ValueError("The end date must be on or after the start date.")

    windows = []
    for offset in range((end - start).days):
        first = start + timedelta(days=offset)
        second = first + timedelta(days=1)
        conflicts, unverified = [], []
        for day in (first, second):
            record = calendar.get(day, Day("missing"))
            conflicts.extend(f"{day:%a}: {name}" for name in record.activities)
            if record.coverage != "current":
                unverified.append(f"{day:%a}: {record.coverage} records")
        windows.append(Window(first, second, tuple(conflicts), tuple(unverified)))
    return windows


def sample() -> dict[date, Day]:
    return {
        date(2026, 1, 5): Day("current", ("Calibration",)),
        date(2026, 1, 6): Day("current"),
        date(2026, 1, 7): Day("stale"),
        date(2026, 1, 8): Day("current"),
        date(2026, 1, 9): Day("current"),
    }


if __name__ == "__main__":
    results = check_windows(sample(), date(2026, 1, 5), date(2026, 1, 9))
    for pair in results:
        reasons = "; ".join(pair.conflicts + pair.unverified)
        print(f"{pair.start:%a} + {pair.end:%a}  {pair.status:<11} {reasons}".rstrip())

    earliest = next((p for p in results if p.status == "Eligible"), None)
    if earliest:
        print(f"First candidate: {earliest.start:%A} and {earliest.end:%A}")
    else:
        print("No verified pair in this date range.")
