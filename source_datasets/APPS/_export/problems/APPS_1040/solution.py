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
        _SRC = "import sys\nreadline = sys.stdin.readline\n\n# f\u304c\u6765\u305f\u3089stack\u306b[0]\u3092append\u3059\u308b\u3002\n# o\u304c\u6765\u305f\u3068\u304d\u3001\u6700\u5f8c\u5c3e\u304c[0]\u3060\u3063\u305f\u3089[1]\u306b\u3059\u308b\n# x\u304c\u6765\u305f\u3068\u304d\u3001\u6700\u5f8c\u5c3e\u304c[1]\u306a\u3089pop\u3059\u308b\u3002\u3053\u306e\u3068\u304d3\u3092\u5f15\u304f\n\nN = int(readline())\nS = readline().rstrip()\n\nans = N\nstack = []\n\nfor s in S:\n  if s == \"f\":\n    stack.append(0)\n  elif s == \"o\":\n    if stack and stack[-1] == 0:\n      stack[-1] = 1\n    else:\n      # \u6700\u5f8c\u304cf\u3067\u306a\u3044\u72b6\u614b\u3067o\u304c\u6765\u305f\u6642\u3001\u3053\u306eo\u304c\u6d88\u3048\u308b\u3053\u3068\u306f\u306a\u3044\u3002\n      stack = []\n  elif s == \"x\":\n    if stack and stack[-1] == 1:\n      stack.pop()\n      ans -= 3\n    else:\n      stack = []\n  else:\n    stack = []\n      \nprint(ans)"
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
