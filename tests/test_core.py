import unittest
from datetime import date, timedelta

from app.core import Flashcard, StudyTask, build_daily_plan, due_flashcards


class StudyCloudTests(unittest.TestCase):
    def test_daily_plan_respects_available_time(self):
        tasks = [
            StudyTask("A", "Math", 60, priority=5),
            StudyTask("B", "Physics", 60, priority=4),
            StudyTask("C", "History", 30, priority=1),
        ]
        plan = build_daily_plan(tasks, 90)
        self.assertLessEqual(sum(task.minutes for task in plan), 90)
        self.assertEqual(plan[0].title, "A")

    def test_completed_tasks_are_excluded(self):
        tasks = [StudyTask("Done", "Math", 30, completed=True)]
        self.assertEqual(build_daily_plan(tasks, 120), [])

    def test_flashcard_interval_grows_when_remembered(self):
        today = date(2026, 12, 26)
        card = Flashcard("Q", "A", next_review=today)
        card.review(True, today=today)
        self.assertEqual(card.box, 2)
        self.assertEqual(card.next_review, today + timedelta(days=2))

    def test_due_flashcards(self):
        today = date(2026, 12, 26)
        cards = [
            Flashcard("Q1", "A1", next_review=today),
            Flashcard("Q2", "A2", next_review=today + timedelta(days=1)),
        ]
        self.assertEqual(len(due_flashcards(cards, today)), 1)


if __name__ == "__main__":
    unittest.main()
