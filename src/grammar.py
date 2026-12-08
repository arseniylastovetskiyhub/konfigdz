"""Модуль содержит грамматику учебного
конфигурационного языка (вариант 18)."""

CONFIG_GRAMMAR = r"""
    start: statement*
    statement: const_decl | expression

    const_decl: "def" name ":=" expression

    ?expression: term
               | expression "+" term -> add
               | expression "-" term -> sub

    ?term: factor
         | term "*" factor -> mul
         | term "/" factor -> div

    ?factor: primary
           | "+" primary -> pos
           | "-" primary -> neg

    ?primary: number
            | string
            | array
            | dict
            | name
            | const_expr
            | func_len
            | func_concat

    const_expr: "#[" expression "]"

    func_len: "len" "(" expression ")"
    func_concat: "concat" "(" expression "," expression ")"

    array: "(" [expression ("," expression)*] ")"
    dict: "struct" "{" [dict_pair ("," dict_pair)*] "}"
    dict_pair: name "=" expression

    number: /[+-]?\d+\.\d+/
    string: /'[^']*'/
    name: /[a-zA-Z][a-zA-Z0-9]*/

    COMMENT: /\*>.*/
    %ignore COMMENT
    %ignore /\s+/
"""
