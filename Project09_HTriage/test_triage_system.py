import unittest
from triage_system import TriageSystem

class TestTriageSystem(unittest.TestCase):
    '''
        Unit Tests for severity order, ties, peek, empty queue, invalid input,
        size (if empty or clear additionally), and arrivals
    '''
    def setUp(self):
        self.queue = TriageSystem()

    def test_higher_severity(self):
        self.queue.add_patient("Bill", 3)
        self.queue.add_patient("Bart", 5)
        self.queue.add_patient("Elm", 1)
        self.assertEqual(self.queue.process_next(), ("Bart", 5))

    def test_equal_severity(self):
        self.queue.add_patient("Bart", 5)
        self.queue.add_patient("Andrew", 5)
        self.assertEqual(self.queue.process_next(), ("Bart", 5))
        self.assertEqual(self.queue.process_next(), ("Andrew", 5))

    def test_peek_remove(self):
        self.queue.add_patient("Chance", 4)
        before = self.queue.size()
        self.assertEqual(self.queue.peek_next(), ("Chance", 4))
        self.assertEqual(self.queue.size(), before)

    def test_empty_queue(self):
        self.assertIsNone(self.queue.process_next())
        self.assertIsNone(self.queue.peek_next())

    def test_invalid_input(self):
        self.queue.add_patient("Dina", 3)
        with self.assertRaises(ValueError):
            self.queue.add_patient("", 4)
        with self.assertRaises(ValueError):
            self.queue.add_patient("Maphaahl", 9)
        self.assertEqual(self.queue.size(), 1)
        self.assertEqual(self.queue.peek_next(), ("Dina", 3))

    def test_size_empty(self):
        self.assertTrue(self.queue.is_empty())
        self.queue.add_patient("Garuda", 2)
        self.queue.add_patient("Rim", 4)
        self.assertFalse(self.queue.is_empty())
        self.assertEqual(self.queue.size(), 2)
        self.queue.process_next()
        self.assertFalse(self.queue.is_empty())
        self.assertEqual(self.queue.size(), 1)
        self.queue.clear()
        self.assertTrue(self.queue.is_empty())
        self.assertEqual(self.queue.size(), 0)

    def test_arrivals(self):
        self.queue.add_patient("A", 4)
        self.queue.process_next()
        self.queue.add_patient("B", 5)
        self.queue.add_patient("C", 1)
        self.queue.add_patient("D", 5)
        self.assertEqual(self.queue.process_next(), ("B", 5))
        self.assertEqual(self.queue.process_next(), ("D", 5))
        self.assertEqual(self.queue.process_next(), ("C", 1))
        self.assertIsNone(self.queue.process_next())


if __name__ == "__main__":
    unittest.main()
