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
        _SRC = "n, m = map(int, input().split())\na = list(map(int, input().split()))\na.sort()\ns = 0\ncount = 1\ni = 0\nanswer = []\nwhile i < len(a) and s <= m:\n    if a[i] == count:\n        i += 1\n        count += 1\n    else:\n        s += count\n        answer.append(count)\n        count += 1\nif s > m:\n    s = s - count + 1\n    print(len(answer) - 1)\n    for i in range(len(answer) - 1):\n        print(answer[i], end = ' ')\nelif s == m:\n    print(len(answer))\n    for i in range(len(answer)):\n        print(answer[i], end = ' ')\nelse:\n    while s <= m:\n        s += count\n        answer.append(count)\n        count += 1\n    if s == m:\n        print(len(answer))\n        for i in range(len(answer)):\n            print(answer[i], end = ' ')\n    else:\n        s = s - count + 1\n        print(len(answer) - 1)\n        for i in range(len(answer) - 1):\n            print(answer[i], end = ' ')"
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
