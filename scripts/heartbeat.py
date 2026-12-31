"""Logs one scheduled run and redraws the profile.

python3 scripts/heartbeat.py --log   add the current time to activity.log, then redraw
python3 scripts/heartbeat.py         only redraw
"""
import datetime as dt
import pathlib
import re
import statistics
import sys

import draw

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLANNED = dt.time(6, 17)  # keep in step with cron in daily-commit.yml
LANES = 14
DAY = dt.timedelta(days=1)


def read_runs(text):
    """Return [(planned day, minutes late)], oldest first.

    GitHub does not say which planned start a run belongs to, so each run is
    counted from the last 06:17 before it. A delay over 24 hours would look shorter.
    """
    runs = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        started = dt.datetime.strptime(line.strip(), "%Y-%m-%d %H:%M:%S UTC")
        gun = dt.datetime.combine(started.date(), PLANNED)
        if started < gun:
            gun -= DAY
        runs.setdefault(gun.date(), int((started - gun).total_seconds()) // 60)
    return sorted(runs.items())


def main():
    log = ROOT / "activity.log"
    if "--log" in sys.argv:
        with log.open("a", encoding="utf-8", newline="\n") as file:
            file.write(f"{dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M:%S} UTC\n")

    runs = read_runs(log.read_text(encoding="utf-8"))
    day, late = runs[-1]
    delays = [minutes for _, minutes in runs]
    missed = (day - runs[0][0]).days + 1 - len(runs)
    podium = sorted(runs, key=lambda run: run[1])[:3]
    beaten = sum(minutes > late for minutes in delays[:-1])
    worst_day, worst = max(runs, key=lambda run: run[1])
    started = dt.datetime.combine(day, PLANNED) + dt.timedelta(minutes=late)
    planned = f"{PLANNED:%H:%M}"

    def save(name, text):
        (ROOT / name).write_text(text, encoding="utf-8", newline="\n")

    save("assets/banner.svg", draw.banner(
        late, f"Vasily, a pixel cat, runs under a stadium board: {draw.spell(late)} late"))
    save("assets/track.svg", draw.track(
        runs[-LANES:][::-1], planned, f"Delay of the last {min(LANES, len(runs))} runs, newest first"))

    save("assets/podium.svg", draw.podium(
        podium, "Smallest delays: " + ", ".join(f"{draw.spell(m)} on {d:%d %b %Y}" for d, m in podium)))

    block = f"""<!-- heartbeat:start -->
### 📣 {draw.spell(late)} late!

The start was planned for {day:%d %b %Y}, {planned} UTC. Vasily got going on {started:%d %b} at {started:%H:%M}. That beats {beaten} of his {len(runs) - 1} earlier runs.

| 🐾 Runs | 😴 Missed days | ⏱️ Median delay | 🐌 Longest wait |
| :---: | :---: | :---: | :---: |
| **{len(runs)}** | **{missed}** | **{draw.spell(int(statistics.median(delays)))}** | **{draw.spell(worst)}**<br>{worst_day:%d %b %Y} |
<!-- heartbeat:end -->"""
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    readme, found = re.subn(
        r"<!-- heartbeat:start -->.*?<!-- heartbeat:end -->", lambda _: block, readme, flags=re.S)
    if found != 1:
        sys.exit("README.md must have exactly one heartbeat block")
    save("README.md", readme)
    print(f"run {len(runs)}, {draw.spell(late)} late")


if __name__ == "__main__":
    main()
