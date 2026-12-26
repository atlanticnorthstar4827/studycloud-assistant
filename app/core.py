from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import Iterable


@dataclass
class StudyTask:
    title: str
    subject: str
    minutes: int
    priority: int = 3
    due: date | None = None
    completed: bool = False

    def score(self, today: date | None = None) -> float:
        today = today or date.today()
        urgency = 0.0
        if self.due:
            days_left = max((self.due - today).days, 0)
            urgency = 10.0 / (days_left + 1)
        return self.priority * 2 + urgency + min(self.minutes, 120) / 60


@dataclass
class Flashcard:
    question: str
    answer: str
    box: int = 1
    next_review: date = field(default_factory=date.today)

    def review(self, remembered: bool, today: date | None = None) -> None:
        today = today or date.today()
        if remembered:
            self.box = min(self.box + 1, 5)
        else:
            self.box = 1
        intervals = {1: 1, 2: 2, 3: 4, 4: 7, 5: 14}
        self.next_review = today + timedelta(days=intervals[self.box])


def build_daily_plan(tasks: Iterable[StudyTask], available_minutes: int) -> list[StudyTask]:
    """Return the highest-value unfinished tasks that fit in the available time."""
    candidates = [task for task in tasks if not task.completed]
    candidates.sort(key=lambda task: task.score(), reverse=True)

    plan: list[StudyTask] = []
    used = 0
    for task in candidates:
        if used + task.minutes <= available_minutes:
            plan.append(task)
            used += task.minutes
    return plan


def due_flashcards(cards: Iterable[Flashcard], today: date | None = None) -> list[Flashcard]:
    today = today or date.today()
    return [card for card in cards if card.next_review <= today]
