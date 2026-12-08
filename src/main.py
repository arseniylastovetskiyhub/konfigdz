"""Главный модуль программы-транслятора."""
import sys
import argparse
import yaml
import lark
from grammar import CONFIG_GRAMMAR

ZERO = 0.0
TUPLE_LENGTH = 2


class ConfigTransformer(lark.Transformer):
    """Преобразует дерево разбора в объекты Python."""

    def __init__(self):
        """Создаёт трансформер с пустым
        словарём переменных."""
        super().__init__()
        self.variables = {}

    def resolve(self, val):
        """Подставляет значение переменной,
        если нужно."""
        if (
            isinstance(val, tuple)
            and len(val) == TUPLE_LENGTH
            and val[0] == 'var'
        ):
            name = val[1]
            if name in self.variables:
                return self.variables[name]
            raise ValueError(f"Undefined: {name}")
        return val

    def start(self, items):
        """Возвращает итоговый результат разбора."""
        if not self.variables and items:
            return items[-1]
        return self.variables

    def statement(self, items):
        """Обрабатывает одно выражение."""
        return items[0]

    def const_decl(self, items):
        """Объявляет новую константу."""
        var_tuple = items[0]
        name = var_tuple[1]
        value = self.resolve(items[1])
        self.variables[name] = value
        return value

    def add(self, items):
        """Складывает два значения."""
        return self.resolve(items[0]) \
               + self.resolve(items[1])

    def sub(self, items):
        """Вычитает второе значение из первого."""
        return self.resolve(items[0]) \
               - self.resolve(items[1])

    def mul(self, items):
        """Перемножает два значения."""
        return self.resolve(items[0]) \
               * self.resolve(items[1])

    def div(self, items):
        """Делит первое значение на второе."""
        a = self.resolve(items[0])
        b = self.resolve(items[1])
        if b == ZERO:
            raise ValueError("Division by zero")
        return a / b

    def pos(self, items):
        """Применяет унарный плюс."""
        return +self.resolve(items[0])

    def neg(self, items):
        """Применяет унарный минус."""
        return -self.resolve(items[0])

    def const_expr(self, items):
        """Вычисляет константное выражение."""
        return self.resolve(items[0])

    def func_len(self, items):
        """Возвращает длину строки или массива."""
        return len(self.resolve(items[0]))

    def func_concat(self, items):
        """Склеивает две строки или два массива."""
        return self.resolve(items[0]) \
               + self.resolve(items[1])

    def array(self, items):
        """Создаёт список из элементов."""
        return [self.resolve(item) for item in items]

    def dict(self, items):
        """Создаёт словарь из пар."""
        return dict(items)

    def dict_pair(self, items):
        """Создаёт пару ключ-значение."""
        var_tuple = items[0]
        name = var_tuple[1]
        return (name, self.resolve(items[1]))

    def number(self, children):
        """Преобразует токен в число."""
        return float(children[0])

    def string(self, children):
        """Преобразует токен в строку."""
        return str(children[0])[1:-1]

    def name(self, children):
        """Возвращает маркер переменной."""
        return ('var', str(children[0]))


def parse_args():
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Транслятор конфига в YAML"
    )
    parser.add_argument(
        "-o", "--output",
        required=True,
        help="Путь к выходному YAML-файлу"
    )
    return parser.parse_args()


def process_input(text):
    """Разбирает и преобразует входной текст."""
    parser = lark.Lark(
        CONFIG_GRAMMAR, parser="lalr"
    )
    tree = parser.parse(text)
    transformer = ConfigTransformer()
    return transformer.transform(tree)


def write_yaml(path, data):
    """Записывает данные в YAML-файл."""
    with open(path, "w",
              encoding="utf-8") as f:
        yaml.dump(
            data, f, allow_unicode=True
        )


def main():
    """Точка входа в программу."""
    args = parse_args()
    text = sys.stdin.read()
    try:
        result = process_input(text)
    except (
        lark.exceptions.LarkError,
        ValueError
    ) as err:
        print(
            f"Error: {err}",
            file=sys.stderr
        )
        sys.exit(1)
    write_yaml(args.output, result)


if __name__ == "__main__":
    main()
