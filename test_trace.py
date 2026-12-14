import unittest
from loop_trace import trace

class TraceTests(unittest.TestCase):
    def test_repeat(self):
        rows = trace('repeat')
        n = rows.index(('RESET', 0))
        self.assertEqual(rows[n:n+3], [('RESET',0),('CONTINUE',0),('GUARD_TRUE',0)])
        self.assertEqual(rows.count(('RESET',0)), 2)
        self.assertEqual(rows[-1][0], 'BUDGET_STOP')

    def test_exit_is_immediate(self):
        rows = trace('exit')
        self.assertEqual(rows[-3:], [('STEP',3),('RESET',0),('BREAK',0)])

    def test_continue_without_reset_exits_naturally(self):
        rows = trace('control')
        self.assertEqual(rows[-2:], [('CONTINUE',3),('GUARD_FALSE',3)])

    def test_budget_rejects_bool_and_float(self):
        for bad in (True, 2.5):
            with self.subTest(budget=bad), self.assertRaises(ValueError):
                trace('control', budget=bad)

    def test_bad_budget_or_mode(self):
        for args in [('other', 5), ('repeat',0)]:
            with self.assertRaises(ValueError):
                trace(*args)

if __name__ == '__main__':
    unittest.main()
