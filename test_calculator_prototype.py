import unittest
import tkinter as tk
from calculator_prototype import ModernCalculatorPrototype


class TestCalculatorPrototype(unittest.TestCase):
    def setUp(self):
        self.app = ModernCalculatorPrototype()
        # Withdraw window so it is headless during test execution
        self.app.root.withdraw()

    def tearDown(self):
        self.app.root.destroy()

    def test_initial_state(self):
        self.assertEqual(self.app.current_expr, "")
        self.assertEqual(self.app.history_expr, "")

    def test_append_digits(self):
        self.app.append_char("1")
        self.app.append_char("2")
        self.assertEqual(self.app.current_expr, "12")

    def test_operators_and_double_operator_prevention(self):
        self.app.append_char("5")
        self.app.append_char("+")
        self.app.append_char("-")  # Should replace '+' with '-'
        self.assertEqual(self.app.current_expr, "5-")

    def test_calculate_standard(self):
        self.app.append_char("7")
        self.app.append_char("×")
        self.app.append_char("8")
        self.app.calculate()
        self.assertEqual(self.app.current_expr, "56")
        self.assertEqual(self.app.history_expr, "7×8 =")

    def test_negate(self):
        self.app.append_char("5")
        self.app.append_char("+")
        self.app.append_char("3")
        self.app.negate()
        self.assertEqual(self.app.current_expr, "5-3")
        self.app.negate()
        self.assertEqual(self.app.current_expr, "5+3")

    def test_division_by_zero(self):
        self.app.append_char("8")
        self.app.append_char("÷")
        self.app.append_char("0")
        self.app.calculate()
        self.assertEqual(self.app.current_expr, "Cannot divide by zero")

    def test_percentage(self):
        self.app.append_char("5")
        self.app.append_char("0")
        self.app.append_char("%")
        self.app.calculate()
        self.assertEqual(self.app.current_expr, "0.5")


if __name__ == "__main__":
    unittest.main()
