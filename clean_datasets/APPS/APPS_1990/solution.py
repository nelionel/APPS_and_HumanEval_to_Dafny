import sys, os, math
from io import StringIO

def solve(stdin_input: str) -> str:
    _old_stdin = sys.stdin
    _old_stdout = sys.stdout
    _buf = stdin_input if isinstance(stdin_input, str) else str(stdin_input)
    if not _buf.endswith('\n'): _buf = _buf + '\n'
    sys.stdin = StringIO(_buf)
    sys.stdout = StringIO()
    try:
        _SRC = "# reproduction of solution \u2116 66039386 by @windhunterSB\nimport sys\n\n\n# inf = open('input.txt', 'r')\n# reader = (line.rstrip() for line in inf)\nreader = (s.rstrip() for s in sys.stdin)\n\nn = int(next(reader))\noperations = next(reader)\n\n# inf.close()\n\nleft_sum = [0] * (n + 2)   # for s[:i+1]\nright_sum = [0] * (n + 2)  # for s[i:][::-1]\nleft_min = [0] * (n + 2)   # min - validation of bracket sequence\nright_min = [0] * (n + 2)  \nleft_max = [0] * (n + 2)   # max - depth of bracket sequence\nright_max = [0] * (n + 2)\ntext = [0] * (n + 2)       # entered text, letters marked as 0\n\nop_map = {'(': 1,\n          ')': -1}\nans = []\ni = 1  # cursor loc i >= 1\nfor op in operations:\n    if op == 'L':\n        i = max(1, i - 1)\n    elif op == 'R':\n        i += 1\n    else:\n        text[i] = op_map.get(op, 0)\n        \n    left_sum[i] = left_sum[i - 1] + text[i]\n    left_min[i] = min(left_min[i - 1], left_sum[i])\n    left_max[i] = max(left_max[i - 1], left_sum[i])\n    \n    right_sum[i] = right_sum[i + 1] - text[i]  # -text[i] cause of symmetry\n    right_min[i] = min(right_min[i + 1], right_sum[i])\n    right_max[i] = max(right_max[i + 1], right_sum[i])\n    \n    correct = left_min[i] >= 0 and right_min[i + 1] >= 0 and left_sum[i] == right_sum[i + 1]\n    status = max(left_max[i], right_max[i + 1]) if correct else -1\n    ans.append(status)\n    \nprint(*ans)\n"
        _env = {'__name__': '__main__'}
        try:
            exec(compile(_SRC, '<apps_solution>', 'exec'), _env)
        except SystemExit:
            pass
        return sys.stdout.getvalue()
    except Exception:
        return sys.stdout.getvalue()
    finally:
        sys.stdin = _old_stdin
        sys.stdout = _old_stdout
