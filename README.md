<p align="center"><img src="assets/banner.svg" alt="Vasily, an orange pixel cat, runs past a cheering crowd of cats. The stadium board shows his latest delay" width="100%"></p>

Meet Vasily. Every day GitHub is asked to start him at **06:17 UTC**, and every day he is on the line, headband on. Then he waits.

<!-- heartbeat:start -->
### 📣 8 h 06 min late!

The start was planned for 30 Dec 2026, 06:17 UTC. Vasily got going on 30 Dec at 14:23. That beats 6 of his 16 earlier runs.

| 🐾 Runs | 😴 Missed days | ⏱️ Median delay | 🐌 Longest wait |
| :---: | :---: | :---: | :---: |
| **17** | **0** | **7 h 39 min** | **20 h 05 min**<br>15 Dec 2026 |
<!-- heartbeat:end -->

## 🏆 Hall of fame

The three quickest starts so far. A quicker one takes its place on the podium by itself.

<img src="assets/podium.svg" alt="Podium with the three smallest delays" width="100%">

## 🏟️ The last two weeks

Each lane is one day. The bar ends where the run really started, and the quickest one is yellow.

<img src="assets/track.svg" alt="Chart of how late each of the last 14 runs started" width="100%">

## 🔧 When Vasily is not running

<a href="https://runningvs.github.io/maintenance-book/"><img align="left" src="https://raw.githubusercontent.com/runningVs/maintenance-book/main/app/src/assets/icon.svg" alt="Maintenance Book" width="84" hspace="14"></a>

**[Maintenance Book](https://github.com/runningVs/maintenance-book)** remembers what was repaired at home or in a small office, what it cost and what is due next. It works offline, and the data stays in your browser. **[Open the app →](https://runningvs.github.io/maintenance-book/)**

<br clear="left">

<details>
<summary><b>🤖 Who holds the stopwatch?</b></summary>
<br>

A [scheduled workflow](.github/workflows/daily-commit.yml) writes its start time to [`activity.log`](activity.log). [`heartbeat.py`](scripts/heartbeat.py) counts the delay, and [`draw.py`](scripts/draw.py) draws the pictures with Python's standard library alone.

GitHub [warns](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) that scheduled workflows can start late. The daily commits here are made by this job, not by hand.

</details>
