"""Модуль с тестами для парсера."""
import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from main import process_input


class TestParser(unittest.TestCase):
    """Тесты для проверки работы парсера."""

    def test_number(self):
        """Проверяет разбор числа."""
        result = process_input("def a:= 1.5")
        self.assertEqual(result["a"], 1.5)

    def test_negative_number(self):
        """Проверяет разбор отрицательного числа."""
        result = process_input("def a:= -3.14")
        self.assertEqual(result["a"], -3.14)

    def test_string(self):
        """Проверяет разбор строки."""
        result = process_input("def s:= 'hello'")
        self.assertEqual(result["s"], "hello")

    def test_array(self):
        """Проверяет разбор массива."""
        result = process_input("def arr:= (1.0, 2.0, 3.0)")
        self.assertEqual(result["arr"], [1.0, 2.0, 3.0])

    def test_dict(self):
        """Проверяет разбор словаря."""
        text = "def d:= struct{ x= 1.0, y= 2.0 }"
        result = process_input(text)
        self.assertEqual(result["d"], {"x": 1.0, "y": 2.0})

    def test_add(self):
        """Проверяет сложение."""
        text = "def a:= 1.0\ndef b:= #[a + 2.0]"
        result = process_input(text)
        self.assertEqual(result["b"], 3.0)

    def test_sub(self):
        """Проверяет вычитание."""
        text = "def a:= 5.0\ndef b:= #[a - 2.0]"
        result = process_input(text)
        self.assertEqual(result["b"], 3.0)

    def test_mul(self):
        """Проверяет умножение."""
        text = "def a:= 2.0\ndef b:= #[a * 3.0]"
        result = process_input(text)
        self.assertEqual(result["b"], 6.0)

    def test_div(self):
        """Проверяет деление."""
        text = "def a:= 10.0\ndef b:= #[a / 2.0]"
        result = process_input(text)
        self.assertEqual(result["b"], 5.0)

    def test_len(self):
        """Проверяет функцию len."""
        text = "def arr:= (1.0, 2.0, 3.0)\ndef n:= #[len(arr)]"
        result = process_input(text)
        self.assertEqual(result["n"], 3.0)

    def test_concat(self):
        """Проверяет функцию concat."""
        text = "def a:= 'foo'\ndef b:= #[concat(a, 'bar')]"
        result = process_input(text)
        self.assertEqual(result["b"], "foobar")

    def test_comment(self):
        """Проверяет игнорирование комментариев."""
        text = "*> это комментарий\ndef a:= 1.0"
        result = process_input(text)
        self.assertEqual(result["a"], 1.0)


if __name__ == "__main__":
    unittest.main()
