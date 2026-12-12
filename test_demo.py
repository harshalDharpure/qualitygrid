import unittest
from demo import run

class DemoTests(unittest.TestCase):
    def test_scenarios(self):
        self.assertEqual(run('passing')['decision'], 'PASS')
        self.assertEqual(run('failing')['decision'], 'BLOCK')

    def test_invalid(self):
        with self.assertRaises(ValueError):
            run("unknown")

if __name__ == "__main__": unittest.main()
