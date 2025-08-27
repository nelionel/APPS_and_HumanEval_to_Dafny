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
        _SRC = "3\n\nmem = [-1] * 100000\n\ndef f(x):\n    if x == 0:\n        return 0\n    if x < 100000 and mem[x] != -1:\n        return mem[x]\n    if x % 2 == 0:\n        res = f(x // 2)\n    else:\n        res = f((x - 1) // 2) + 1\n    if x < 100000:\n        mem[x] = res\n    return res\n\nn = int(input())\na = list(map(int, input().split()))\ncnt = {}\nfor v in a:\n    k = f(v)\n    cnt[k] = cnt.get(k, 0) + 1\nprint(sum([v * (v - 1) // 2 for v in list(cnt.values())]))\n"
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
