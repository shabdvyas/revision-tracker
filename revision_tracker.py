#!/usr/bin/env python3
"""Revision Tracker — spaced-repetition tracking for study topics.

Usage:
    python3 revision_tracker.py                                  # demo report
    python3 revision_tracker.py --add "Photosynthesis" --subject Biology
    python3 revision_tracker.py --revise "Photosynthesis"

Review intervals (days) grow after each successful revision: 1, 3, 7, 14, 30.
"""

import argparse
import json
import os
from datetime import date, timedelta

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "revisions.json")
INTERVALS = [1, 3, 7, 14, 30]


def next_review(last_revised, reviews_done):
    """Next review date from the spaced-repetition schedule."""
    step = min(reviews_done, len(INTERVALS) - 1)
    return last_revised + timedelta(days=INTERVALS[step])


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def add_topic(data, topic, subject):
    """Add a new topic (due for first review tomorrow)."""
    data[topic] = {"subject": subject,
                   "last_revised": date.today().isoformat(),
                   "reviews": 0}
    return data


def mark_revised(data, topic):
    """Record a revision: bump the review count and stamp today's date."""
    if topic not in data:
        raise KeyError(f"Topic not found: {topic}")
    data[topic]["reviews"] += 1
    data[topic]["last_revised"] = date.today().isoformat()
    return data


def due_topics(data, today=None):
    """Topics whose next review date is today or earlier, sorted by due date."""
    today = today or date.today()
    due = []
    for topic, info in data.items():
        last = date.fromisoformat(info["last_revised"])
        due_date = next_review(last, info["reviews"])
        if due_date <= today:
            due.append((topic, info["subject"], due_date, info["reviews"]))
    return sorted(due, key=lambda item: item[2])


def status_report(data, today=None):
    """Full revision status report as text."""
    today = today or date.today()
    lines = ["Revision Tracker — Spaced Repetition", "=" * 52]
    if not data:
        return "\n".join(lines + ["No topics tracked yet. Add one with --add."])
    for topic, info in sorted(data.items()):
        last = date.fromisoformat(info["last_revised"])
        due_date = next_review(last, info["reviews"])
        state = "DUE NOW" if due_date <= today else f"due {due_date.isoformat()}"
        lines.append(f"{topic:<28} {info['subject']:<14} "
                     f"reviews: {info['reviews']}  {state}")
    due = due_topics(data, today)
    lines.append("-" * 52)
    lines.append(f"{len(due)} of {len(data)} topic(s) due for revision today.")
    return "\n".join(lines)


def demo_data():
    """Sample data (in memory only) for the demo run."""
    today = date.today()
    return {
        "Photosynthesis": {"subject": "Biology",
                           "last_revised": (today - timedelta(days=8)).isoformat(),
                           "reviews": 2},
        "Quadratic Equations": {"subject": "Maths",
                                "last_revised": (today - timedelta(days=2)).isoformat(),
                                "reviews": 1},
        "Newton's Laws": {"subject": "Physics",
                          "last_revised": (today - timedelta(days=15)).isoformat(),
                          "reviews": 3},
        "French Revolution": {"subject": "History",
                              "last_revised": today.isoformat(), "reviews": 0},
    }


def main():
    parser = argparse.ArgumentParser(description="Track revision with spaced repetition.")
    parser.add_argument("--add", help="Add a topic to track")
    parser.add_argument("--subject", default="General", help="Subject of the topic")
    parser.add_argument("--revise", help="Mark a topic as revised today")
    args = parser.parse_args()

    if args.add:
        data = load_data()
        add_topic(data, args.add, args.subject)
        save_data(data)
        print(f"Added '{args.add}' ({args.subject}). First review due tomorrow.")
        return
    if args.revise:
        data = load_data()
        try:
            mark_revised(data, args.revise)
        except KeyError as exc:
            print(exc)
            return
        save_data(data)
        print(f"Revised '{args.revise}'. Next review: "
              f"{next_review(date.today(), data[args.revise]['reviews']).isoformat()}")
        return

    # Demo: show a report from sample data (nothing is saved).
    print(status_report(demo_data()))


if __name__ == "__main__":
    main()
