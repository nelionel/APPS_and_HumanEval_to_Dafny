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
        _SRC = "def main():\n    import sys\n    \n    tokens = [int(i) for i in sys.stdin.read().split()]\n    tokens.reverse()\n    \n    n = tokens.pop()\n    people = [(tokens.pop(), tokens.pop()) for i in range(n)]\n    \n    result = float(\"inf\")\n    for i in range(n):\n        for j in range(2):\n            maxh = people[i][j]\n            S = people[i][j ^ 1]\n            for k in range(n):\n                if k != i:\n                    w, h = people[k]\n                    w, h = min(w, h), max(w, h)\n                    if w > maxh:\n                        S = float(\"inf\")\n                        break\n                    if h > maxh:\n                        S += h\n                    else:\n                        S += w\n            result = min(result, S * maxh)\n    \n    print(result)\n                \n    \n    \nmain()\n"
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
