#!/usr/bin/env python3
"""Evaluate bounded decimal arithmetic; units are labels, never conversions."""

import argparse
import ast
from decimal import Decimal, DecimalException, Inexact, ROUND_HALF_EVEN, Underflow, localcontext
import json
import sys

PRECISION = 28
MAX_LENGTH = 1000
MAX_NODES = 128
MAX_EXPONENT = 12
MAX_MAGNITUDE = 1000


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)


def bounded(value):
    magnitude = value.copy_abs()
    if not value.is_finite() or (value and not (Decimal("1e-1000") <= magnitude <= Decimal("1e1000"))):
        raise ValueError("magnitude must stay between 1e-1000 and 1e1000 (or zero)")
    return value


def evaluate_node(node, expression):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        literal = ast.get_source_segment(expression, node)
        if literal is None or any(c not in "0123456789._eE+-" for c in literal):
            raise ValueError("only decimal numeric literals are supported")
        return bounded(Decimal(literal))
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
        value = evaluate_node(node.operand, expression)
        return bounded(+value if isinstance(node.op, ast.UAdd) else -value)
    if isinstance(node, ast.BinOp):
        if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow)):
            raise ValueError("supported operators: + - * / **")
        left = evaluate_node(node.left, expression)
        right = evaluate_node(node.right, expression)
        if isinstance(node.op, ast.Add):
            value = left + right
        elif isinstance(node.op, ast.Sub):
            value = left - right
        elif isinstance(node.op, ast.Mult):
            value = left * right
        elif isinstance(node.op, ast.Div):
            value = left / right
        else:
            if right != right.to_integral_value() or abs(right) > MAX_EXPONENT:
                raise ValueError("power requires an integer exponent between -12 and 12")
            value = left ** int(right)
        return bounded(value)
    raise ValueError("only numbers, parentheses and + - * / ** are supported")


def calculate(expression, unit=None, assumptions=None):
    expression = expression.strip()
    if not expression or len(expression) > MAX_LENGTH:
        raise ValueError("expression must contain 1 to 1000 characters")
    assumptions = [] if assumptions is None else assumptions
    if unit is not None and (not unit.strip() or len(unit) > 100):
        raise ValueError("unit label must contain 1 to 100 characters")
    if len(assumptions) > 20 or any(not x.strip() or len(x) > 1000 for x in assumptions):
        raise ValueError("provide at most 20 nonblank assumptions, each at most 1000 characters")
    tree = ast.parse(expression, mode="eval")
    if sum(1 for _ in ast.walk(tree)) > MAX_NODES:
        raise ValueError("expression is too complex (maximum 128 syntax nodes)")
    with localcontext() as context:
        context.prec = PRECISION
        context.rounding = ROUND_HALF_EVEN
        context.Emax = MAX_MAGNITUDE
        context.Emin = -MAX_MAGNITUDE
        context.traps[Underflow] = True
        context.clear_flags()
        value = bounded(+evaluate_node(tree.body, expression))
        inexact = bool(context.flags[Inexact])
    return {
        "expression": expression,
        "result": str(value),
        "unit": unit,
        "assumptions": assumptions,
        "precision": PRECISION,
        "rounding": "ROUND_HALF_EVEN",
        "inexact": inexact,
        "unit_semantics": "label_only; no conversion or dimensional validation",
    }


def main(argv=None):
    parser = Parser(description=__doc__)
    parser.add_argument("expression", help="decimal arithmetic; use -- before a leading minus")
    parser.add_argument("--unit", help="optional result label, e.g. EUR/year")
    parser.add_argument("--assumption", action="append", default=[], help="repeat to record assumptions")
    try:
        args = parser.parse_args(argv)
        report = calculate(args.expression, args.unit, args.assumption)
    except (ValueError, SyntaxError, DecimalException, RecursionError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
