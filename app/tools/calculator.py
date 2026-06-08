"""Calculator tool: safe expression evaluation using Python's AST."""

import ast
import math
import operator

ALLOWED_OPS: dict[type, callable] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

ALLOWED_FUNCS: dict[str, callable] = {
    "sqrt": math.sqrt,
    "abs": abs,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "log": math.log,
    "log10": math.log10,
    "ceil": math.ceil,
    "floor": math.floor,
    "round": round,
    "pi": math.pi,
    "e": math.e,
}


def calculate(expression: str) -> dict:
    expr = expression.strip()
    if not expr:
        return {"status": "error", "message": "Expression must not be empty"}

    try:
        tree = ast.parse(expr, mode="eval")
        result = _eval_node(tree.body)
        return {"status": "success", "expression": expr, "result": result}
    except ZeroDivisionError:
        return {"status": "error", "message": "Division by zero"}
    except (SyntaxError, ValueError, TypeError, OverflowError) as e:
        return {"status": "error", "message": f"Invalid expression: {e}"}


def _eval_node(node):
    match node:
        case ast.Constant(value):
            return value
        case ast.BinOp(left=left, op=op, right=right):
            op_type = type(op)
            if op_type not in ALLOWED_OPS:
                raise ValueError(f"Operator '{op_type.__name__}' not allowed")
            return ALLOWED_OPS[op_type](_eval_node(left), _eval_node(right))
        case ast.UnaryOp(op=op, operand=operand):
            op_type = type(op)
            if op_type not in ALLOWED_OPS:
                raise ValueError(f"Unary operator '{op_type.__name__}' not allowed")
            return ALLOWED_OPS[op_type](_eval_node(operand))
        case ast.Call(func=ast.Name(id=func_name), args=args):
            if func_name not in ALLOWED_FUNCS:
                raise ValueError(f"Function '{func_name}' not allowed")
            return ALLOWED_FUNCS[func_name](*[_eval_node(a) for a in args])
        case ast.Name(id=name):
            if name in ALLOWED_FUNCS:
                return ALLOWED_FUNCS[name]
            raise ValueError(f"Variable '{name}' not allowed; only constants and math functions")
        case _:
            raise ValueError(f"Unsupported expression type: {type(node).__name__}")
