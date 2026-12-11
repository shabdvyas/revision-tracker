# Revision Tracker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Track study topics with spaced repetition — review each topic at growing intervals (1, 3, 7, 14, 30 days) so it sticks in long-term memory.

## Features

- Spaced-repetition schedule: 1, 3, 7, 14, then 30 days
- Add topics with `--add "Topic" --subject Subject`
- Mark a topic revised with `--revise "Topic"` and get the next due date
- Status report showing which topics are due today
- Progress saved in `revisions.json` next to the script

## How to Run

```bash
python3 revision_tracker.py
python3 revision_tracker.py --add "Photosynthesis" --subject Biology
python3 revision_tracker.py --revise "Photosynthesis"
```

## Example Output

```
Revision Tracker — Spaced Repetition
====================================================
French Revolution            History        reviews: 0  due 2026-12-08
Newton's Laws                Physics        reviews: 3  DUE NOW
Photosynthesis               Biology        reviews: 2  DUE NOW
Quadratic Equations          Maths          reviews: 1  due 2026-12-08
----------------------------------------------------
2 of 4 topic(s) due for revision today.
```

## Author

**Shabd Vyas** — Junior AI Engineer
