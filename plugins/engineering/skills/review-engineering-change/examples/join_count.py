"""Два независимых отношения один-ко-многим меняют количество строк."""
import sqlite3
import unittest

PROPOSED = """
    SELECT j.id, COUNT(i.id), COUNT(f.id)
    FROM jobs j
    LEFT JOIN iterations i ON i.job_id = j.id
    LEFT JOIN files f ON f.job_id = j.id
    GROUP BY j.id ORDER BY j.id
"""

CORRECTED = """
    SELECT j.id,
           (SELECT COUNT(*) FROM iterations i WHERE i.job_id = j.id),
           (SELECT COUNT(*) FROM files f WHERE f.job_id = j.id)
    FROM jobs j ORDER BY j.id
"""


class ReviewTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE jobs(id INTEGER PRIMARY KEY);
            CREATE TABLE iterations(id INTEGER PRIMARY KEY, job_id INTEGER);
            CREATE TABLE files(id INTEGER PRIMARY KEY, job_id INTEGER);
            INSERT INTO jobs VALUES (1), (2);
            INSERT INTO iterations VALUES (10, 1), (11, 1);
            INSERT INTO files VALUES (20, 1), (21, 1), (22, 1);
        """)

    def test_reproduce_multiplication(self) -> None:
        self.assertEqual(self.db.execute(PROPOSED).fetchall(), [(1, 6, 6), (2, 0, 0)])

    def test_counts_are_independent(self) -> None:
        self.assertEqual(self.db.execute(CORRECTED).fetchall(), [(1, 2, 3), (2, 0, 0)])
        self.db.execute("INSERT INTO files VALUES (23, 1)")
        self.assertEqual(self.db.execute(CORRECTED).fetchall(), [(1, 2, 4), (2, 0, 0)])


if __name__ == "__main__":
    unittest.main()
