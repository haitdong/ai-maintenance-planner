# AI maintenance planner for inspection tools

**Which two days are really free?** A blank calendar can mean an inspection tool is available, or it can mean the schedule is out of date. The planner checks the records behind each day before recommending a maintenance window.

**[Watch the 42-second video](https://haitdong.github.io/ai-maintenance-planner/watch.html)**  ·  **[Try the interactive demo](https://haitdong.github.io/ai-maintenance-planner/)**  ·  [Read the Python example](example/planner.py)

[![Watch the planner check a sample week for two consecutive maintenance days on Tool A.](showcase.gif)](https://haitdong.github.io/ai-maintenance-planner/watch.html)

## What I built

I built a Python and Flask calendar for **10 inspection tools across three equipment families**. It compares proposed maintenance windows with scheduled activities and flags conflicts, missing coverage and stale records.

Engineers can ask a read-only AI assistant the same question they would check on the calendar. Both interfaces call the same scheduling functions. The assistant explains the result and links to the source activities so an engineer can verify the recommendation before scheduling work.

## Why Thursday and Friday?

In the sample week, Monday has a calibration and Wednesday’s records are stale. The planner checks all four consecutive pairs for Tool A.

| Window | Result | Evidence |
| --- | --- | --- |
| Mon + Tue | Conflict | Monday’s calibration overlaps maintenance. |
| Tue + Wed | Unverified | Wednesday’s records are stale. |
| Wed + Thu | Unverified | The same gap affects this pair. |
| Thu + Fri | Eligible | Both days have current records and no scheduled activity. |

## Try one change

In the [interactive demo](https://haitdong.github.io/ai-maintenance-planner/), select **Edit week**, change Wednesday’s records from **Stale** to **Current**, then select **Show check**. Three pairs now qualify and **Tuesday + Wednesday** is the earliest. No activity moved. The only change was the quality of the evidence.

## Run the scheduling example

```sh
python example/planner.py
```

The [Python example](example/planner.py) uses the standard library on Python 3.10+. It returns the evidence for each window and treats an absent date as missing coverage. The [interactive presentation](docs/index.html) also runs offline in a browser.

This public reconstruction uses synthetic data. It illustrates the assistant’s workflow with local rules and makes no live model calls or bookings. It contains no production code, equipment identifiers or internal schedules.

[Hai Dong](https://github.com/haitdong) · [Engineering portfolio](https://haitdong.github.io/) · [Photomask inspection analytics](https://github.com/haitdong/photomask-inspection-fpsr) · [Video file (MP4)](docs/AI_Planner_Walkthrough.mp4)
