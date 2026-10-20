"""Check the tutorial's Python solutions and grading branches without a browser.

Run: python3 check_exercises.py
This does not test Pyodide loading or browser UI behaviour.
"""

import ast
from pathlib import Path
import re


def evaluate(source, environment):
    tree = ast.parse(source)
    last = tree.body.pop()
    assert isinstance(last, ast.Expr), "Exercise/check must end with a value"
    exec(compile(ast.Module(body=tree.body, type_ignores=[]), "<exercise>", "exec"), environment)
    return eval(compile(ast.Expression(last.value), "<result>", "eval"), environment)


def main():
    source = Path(__file__).with_name("index.qmd").read_text()
    setups, checks = {}, {}
    for block in re.findall(r"```\{pyodide\}\n(.*?)\n```", source, re.S):
        label = re.search(r"#\| exercise: (\w+)", block)[1]
        if "#| setup: true" in block:
            setups[label] = block
        elif "#| check: true" in block:
            checks[label] = block

    solutions = dict(re.findall(
        r'::: \{\.solution exercise="(\w+)"\}\n```python\n(.*?)\n```', source, re.S
    ))
    assert setups.keys() == checks.keys() == solutions.keys()
    for label, solution in solutions.items():
        environment = {}
        exec(setups[label], environment)
        result = evaluate(solution, environment)
        assert evaluate(checks[label], {"result": result})["correct"], label

    expected = 700 ** 2 / (700 ** 2 + 650 ** 2)
    cases = {
        "pythagorean": [(expected, True), (expected * 100, False), (0.5, False),
                        ("0.537", False), (True, False)],
        "residual": [(94 - 162 * expected, True), (-(94 - 162 * expected), False),
                     (94 - expected, False), ("7", False)],
        "cutoff": [(["A", "B"], True), (["A", "B", "C"], False),
                   (["A"], False), ("AB", False)],
    }
    for label, examples in cases.items():
        for result, correct in examples:
            feedback = evaluate(checks[label], {"result": result})
            assert feedback["correct"] == correct, (label, result, feedback)
            assert isinstance(feedback["message"], str) and feedback["message"]
    print("Passed: 3 worked solutions and 13 grading cases.")


if __name__ == "__main__":
    main()
