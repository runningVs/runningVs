"""Logs one scheduled run and redraws the profile.

python3 scripts/heartbeat.py --log "47 6 * * *"   log this start and redraw, once a day
python3 scripts/heartbeat.py                      only redraw

The text after --log is the cron line that started the run. GitHub can start a
run many hours late, so only this line tells which day the run belongs to.
"""
import datetime as dt
import pathlib
import sys

import draw

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLANNED = dt.time(6, 17)  # the first cron line in daily-commit.yml
LANES = 14
DAY = dt.timedelta(days=1)


def read_runs(text):
    """Return [(planned day, minutes late)], oldest first.

    Every logged run started less than 24 hours after its 06:17, see why_skip.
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


def why_skip(now, cron, runs):
    """Return why this start must not be logged, or None if it counts."""
    minute, hour = map(int, cron.split()[:2])
    planned = dt.datetime.combine(now.date(), dt.time(hour, minute))
    if planned > now:
        planned -= DAY
    day = planned.date()
    if day in dict(runs):
        return f"{day} already has its run"
    if now >= dt.datetime.combine(day, PLANNED) + DAY:
        return f"too late for {day}, the next day has begun"
    return None


def main():
    log = ROOT / "activity.log"
    if "--log" in sys.argv:
        cron = sys.argv[sys.argv.index("--log") + 1]
        now = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)
        reason = why_skip(now, cron, read_runs(log.read_text(encoding="utf-8")))
        if reason:
            print("skip:", reason)
            return
        with log.open("a", encoding="utf-8", newline="\n") as file:
            file.write(f"{now:%Y-%m-%d %H:%M:%S} UTC\n")

    runs = read_runs(log.read_text(encoding="utf-8"))
    late = runs[-1][1]
    podium = sorted(runs, key=lambda run: run[1])[:3]
    planned = f"{PLANNED:%H:%M}"

    def save(name, text):
        (ROOT / name).write_text(text, encoding="utf-8", newline="\n")

    save("assets/banner.svg", draw.banner(
        late, f"Vasily, a pixel cat, runs under a stadium board: {draw.spell(late)} late"))
    save("assets/track.svg", draw.track(
        runs[-LANES:][::-1], planned, f"Delay of the last {min(LANES, len(runs))} runs, newest first"))
    save("assets/podium.svg", draw.podium(
        podium, "Smallest delays: " + ", ".join(f"{draw.spell(m)} on {d:%d %b %Y}" for d, m in podium)))
    save("assets/skills.svg", draw.skills(
        "Skills: " + ", ".join(f"{name} ({use})" for name, use, _ in draw.SKILLS)))
    print(f"run {len(runs)}, {draw.spell(late)} late")


if __name__ == "__main__":
    main()
