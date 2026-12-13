import datetime, pathlib, re

now = datetime.datetime.now(datetime.timezone.utc)
log = pathlib.Path("activity.log")
with log.open("a", encoding="utf-8") as f:
    f.write(now.strftime("%Y-%m-%d %H:%M:%S UTC") + "\n")
lines = log.read_text(encoding="utf-8").split("\n")
days = len({line[:10] for line in lines if line})

block = (
    "<!-- heartbeat:start -->\n"
    f"- **Last run:** {now:%Y-%m-%d %H:%M} UTC\n"
    f"- **Days logged:** {days}\n"
    "<!-- heartbeat:end -->"
)
readme = pathlib.Path("README.md")
text = readme.read_text(encoding="utf-8")
readme.write_text(
    re.sub(r"<!-- heartbeat:start -->.*?<!-- heartbeat:end -->", lambda _: block, text, flags=re.S),
    encoding="utf-8",
)
