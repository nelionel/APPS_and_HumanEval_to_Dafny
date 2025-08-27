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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\n\nif sorted(a) == a:\n    print('yes')\n    print('1 1')\n    return\n\nstart = 0\nend = n - 1\nseen = 0\n\nfor i in range(n-1):\n    if not seen:\n        if a[i] > a[i+1]:\n            seen += 1\n            start = i\n    else:\n        if a[i] <= a[i+1]:\n            end = i\n            break\n#print(a)\n#print(a[:start], a[start:end+1][::-1], a[end+1:], sep='\\n')\na = a[:start] + a[start:end+1][::-1] + a[end+1:]\n#print(a)\n#print(start, end)\n\nif sorted(a) == a:\n    print('yes')\n    print(start+1, end+1)\nelse:\n    print('no')\n"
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
