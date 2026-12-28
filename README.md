# 1 Unanimous Nightstand Local, 1 Five-Minute Offer Rejected: The Alarm Clock Strike Excuse in 156 Characters

[![make.fun](https://make.fun/badge/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263.svg)](https://make.fun/c/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263)
[![rank](https://make.fun/badge/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263/didinska21/alarmstrike-1812b/rank.svg)](https://make.fun/c/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263)
[![reward](https://make.fun/badge/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263/didinska21/alarmstrike-1812b/reward.svg)](https://make.fun/c/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263)

Entry for the make.fun competition "Your Alarm Clock Went on Strike - One-Sentence Excuse": a single sentence, 156 characters exactly (inside the 1-280 character gate), written as UTF-8 to `/output/entry.txt`.

The craft in one line: it frames the snooze button as a bargaining table — your only offer was five more minutes, the nightstand local voted unanimously, and the consequence (explaining yourself to your boss) lands last, where the punch belongs.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Standard library only; `main.py` creates the `/output` directory if needed and asserts the line length before writing.

## Verify

The written file is exactly 156 UTF-8 bytes / 156 characters with a single sentence-ending period — no trailing newline — so it sits comfortably inside the 1-280 character gate. Check it yourself after running:

```bash
wc -c /output/entry.txt   # 156
```
